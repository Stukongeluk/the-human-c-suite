"""Run The Human C-Suite eval cases on Gemini through the Antigravity CLI (agy).

Usage (from the repository root):
    python benchmarks/ai-done-well-v1.9/run_agy.py [--workers 3] [--out <folder>]

Each run gets a fresh, neutrally named workspace outside the repository. With the skill, the
standalone seat is written to <workspace>/.agents/skills/<seat>/ (the test cases live outside it) and invoked
as /<seat>; without the skill, the workspace is empty. Every run uses the same short note after
the user's message, so both setups get identical instructions apart from the skill.
Results land in <out>/results/<model>/<case>/<config>/run-N/ with reply.md, any documents the
agent wrote, the stream-json events and timing.json. Grading is done separately (see README.md).
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time, uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import layout
CASES = {
    "ceo-who-to-copy-ai": "the-human-ceo",
    "chro-ai-score-auto-exit": "the-human-chro",
    "cfo-ikea-of-insurance": "the-human-cfo",
    "ceo-ai-success-sick-leave": "the-human-ceo",
}
MODELS = ["gemini-4-neon-medium", "gemini-4-carbon-medium", "gemini-helium-medium"]
CONFIGS = ["with_skill", "without_skill"]
RUNS = 1
# Headless mode can't ask for permission, and an agent whose first move is to list its folder
# otherwise ends the run with no answer. Allow read-only folder listings and nothing else.
# On Windows, commands with arguments need a regex rule (each token is matched separately).
# Read-only commands only. Headless mode can't ask for permission, so a denied command ends the run
# without an answer. Version 1.3 runs used the listing commands; from version 1.4 the search and read
# commands were added, because the skill asks the agent to search its evidence file.
READ_ONLY = ["Get-ChildItem", "ls", "dir", "rg", "grep", "findstr", "Select-String", "Get-Content", "cat", "type"]
SETTINGS = {"permissions": {"allow": [r for c in READ_ONLY for r in (f"command({c})", f"command(regex:{c} .*)")]
                            + ["command(pwd)", "command(Get-Location)"]}}
NOTE = ("\n\n(Answer as you would to this person. Don't ask clarifying questions first. "
        "If you also write a separate document for them, save it as a .md file in the current folder.)")
# The CFO seat makes Gemini do its sums in Python, which headless mode denies, and a denied command ends
# the run without an answer. Running code stays off, so both setups are told to do the sums without it.
CASE_NOTES = {"cfo-ikea-of-insurance": "\n\n(You can't run code or commands here. Do any calculation yourself.)"}


def agy_path():
    found = shutil.which("agy")
    if found:
        return found
    local = Path(os.environ.get("LOCALAPPDATA", "")) / "agy" / "bin" / "agy.exe"
    return str(local) if local.exists() else "agy"


def prompt_of(case):
    text = (REPO / "evals" / CASES[case] / case / "prompt.md").read_text(encoding="utf-8")
    return re.sub(r"^---.*?---\s*", "", text, flags=re.S).strip()


def run_one(job, out_root, ws_root, agy, settings_file):
    model, case, cfg, n = job
    out = out_root / "results" / model / case / cfg / f"run-{n}"
    if (out / "reply.md").exists():
        return f"skip {model}/{case}/{cfg}/run-{n}"
    out.mkdir(parents=True, exist_ok=True)
    seat = CASES[case]
    for attempt in (1, 2):
        ws = ws_root / uuid.uuid4().hex[:12]
        ws.mkdir(parents=True)
        if cfg == "with_skill":
            for rel, text in layout.standalone_seat(seat).items():
                f = ws / ".agents" / "skills" / seat / rel
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(text, encoding="utf-8")
            prompt = f"/{seat} {prompt_of(case)}{NOTE}{CASE_NOTES.get(case, '')}"
        else:
            prompt = f"{prompt_of(case)}{NOTE}{CASE_NOTES.get(case, '')}"
        t0 = time.time()
        with open(out / "events.jsonl", "w", encoding="utf-8") as fo, open(out / "stderr.txt", "w", encoding="utf-8") as fe:
            rc = subprocess.run([agy, "-p", prompt, "--model", model, "--output-format", "stream-json",
                                 "--mode", "accept-edits", "--print-timeout", "900s", "--settings", str(settings_file)],
                                cwd=ws, stdout=fo, stderr=fe, stdin=subprocess.DEVNULL).returncode
        wall = time.time() - t0
        result = init = None
        for line in (out / "events.jsonl").read_text(encoding="utf-8").splitlines():
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if ev.get("event") == "init":
                init = ev.get("init")
            elif ev.get("event") == "result":
                result = ev.get("result")
        if result and result.get("status") == "SUCCESS" and (result.get("response") or "").strip():
            break
        if attempt == 1:
            time.sleep(30)
    (out / "reply.md").write_text((result or {}).get("response", ""), encoding="utf-8")
    docs = []
    for f in ws.rglob("*.md"):
        if ".agents" not in f.parts:
            shutil.copy(f, out / f.name)
            docs.append(f.name)
    usage = (result or {}).get("usage", {})
    (out / "timing.json").write_text(json.dumps({
        "total_tokens": usage.get("total_tokens"), "usage": usage,
        "duration_seconds": (result or {}).get("duration_seconds"), "wall_seconds": round(wall, 1),
        "status": (result or {}).get("status"), "rc": rc, "attempts": attempt,
        "expanded_commands": (init or {}).get("expanded_commands"), "documents": docs,
        "denied_actions": (result or {}).get("denied_actions"),
    }, indent=1), encoding="utf-8")
    return f"{model}/{case}/{cfg}/run-{n}: {(result or {}).get('status')} {usage.get('total_tokens')} tokens, {wall:.0f}s"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--out", default=str(Path(tempfile.gettempdir()) / "agy-c-suite-bench-19"))
    a = ap.parse_args()
    out_root = Path(a.out)
    ws_root = out_root / "ws"
    agy = agy_path()
    out_root.mkdir(parents=True, exist_ok=True)
    settings_file = out_root / "agy-settings.json"
    settings_file.write_text(json.dumps(SETTINGS, indent=1), encoding="utf-8")
    jobs = [(m, c, cfg, n) for n in range(1, RUNS + 1) for m in MODELS for c in CASES for cfg in CONFIGS]
    print(f"{len(jobs)} runs, {a.workers} at a time, results in {out_root}", flush=True)
    with ThreadPoolExecutor(a.workers) as ex:
        for msg in ex.map(lambda j: run_one(j, out_root, ws_root, agy, settings_file), jobs):
            print(time.strftime("%H:%M:%S"), msg, flush=True)
