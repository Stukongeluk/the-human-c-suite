"""The two layouts of the seats: inside the plugin, and standalone.

The Claude plugin directory refuses a plugin with more than 500 KiB of text
from an organisation that isn't verified. So inside the plugin, the reference
files and evidence blocks that the seats share live once, in a companion skill
(the library), and each seat links to them there.

People who install a single seat as a zip get a standalone copy instead: the
shared files sit in the seat's own references/ folder and the shared blocks are
written out in full, exactly as before. Both layouts are built from the same
sources, so they can't drift apart:

- shared/*.md and shared/blocks/*.md: the canonical shared text;
- plugins/the-human-c-suite/skills/<seat>/: each seat in its plugin form.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "the-human-c-suite"
SKILLS = PLUGIN / "skills"
SHARED = ROOT / "shared"
LIB_NAME = "the-human-c-suite-library"
LIB = SKILLS / LIB_NAME
LIB_REFS_FROM_SKILL = f"../{LIB_NAME}/references/"
LIB_REFS_FROM_REF = f"../../{LIB_NAME}/references/"

# Which library file holds the blocks that live in each seat file.
BLOCK_HOMES = {"evidence.md": "shared-evidence.md", "templates.md": "shared-templates.md"}
BLOCK_HOME_TITLES = {
    "shared-evidence.md": "Evidence shared by all seats",
    "shared-templates.md": "Templates shared by the seats",
}
PLUGIN_ONLY = re.compile(r"\n?<!-- plugin-only -->\n.*?<!-- /plugin-only -->\n?", re.DOTALL)


def manifest() -> dict:
    return json.loads((SHARED / "manifest.json").read_text(encoding="utf-8"))


def shared_names() -> list[str]:
    return sorted(manifest()["files"])


def seats() -> list[str]:
    return sorted(p.name for p in SKILLS.iterdir() if p.is_dir() and p.name != LIB_NAME)


def plugin_version() -> str:
    return json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]


def block_pattern(block: str) -> re.Pattern:
    return re.compile(
        rf"(<!-- shared:{re.escape(block)} -->\n).*?(<!-- /shared:{re.escape(block)} -->)", re.DOTALL
    )


def block_text(block: str) -> str:
    return (SHARED / "blocks" / f"{block}.md").read_text(encoding="utf-8").rstrip() + "\n"


def block_pointer(block: str, home: str) -> str:
    """What a seat file holds in place of a shared block, inside the plugin."""
    headings = [line for line in block_text(block).splitlines() if line.startswith("#")]
    first, rest = headings[0], [h.lstrip("# ").strip() for h in headings[1:]]
    also = f" It also covers: {'; '.join(rest)}." if rest else ""
    return (
        f"{first}\n\nShared by the seats: read this section in "
        f"[{home}]({LIB_REFS_FROM_REF}{home}).{also}\n"
    )


def _own_ref_names() -> set[str]:
    names = set()
    for seat in seats():
        names |= {p.name for p in (SKILLS / seat / "references").glob("*.md")}
    return names - set(shared_names())


def library_files() -> dict[str, str]:
    """Every file of the library skill, by path relative to its folder."""
    files: dict[str, str] = {}
    own = sorted(_own_ref_names() | set(BLOCK_HOMES))
    for name in shared_names():
        text = (SHARED / name).read_text(encoding="utf-8")
        # Links from a shared file to a seat's own file (evidence.md, templates.md)
        # point at the seat that is using the library, not at a file in it.
        for other in own:
            text = text.replace(f"[{other}]({other})", f"your seat's `references/{other}`")
        files[f"references/{name}"] = text

    homes: dict[str, list[str]] = {}
    for block, targets in manifest()["blocks"].items():
        home = BLOCK_HOMES[Path(targets[0]).name]
        homes.setdefault(home, []).append(block)
    for home, blocks in sorted(homes.items()):
        parts = [f"# {BLOCK_HOME_TITLES[home]}\n"]
        parts += [block_text(b) for b in blocks]
        files[f"references/{home}"] = "\n".join(parts)

    rows = []
    for rel in sorted(files):
        title = next((l.lstrip("# ").strip() for l in files[rel].splitlines() if l.startswith("#")), "")
        rows.append(f"| [{Path(rel).name}]({rel}) | {title} |")
    version = plugin_version()
    files["SKILL.md"] = f"""---
name: {LIB_NAME}
description: Shared reference library for the Human C-Suite seats (the-human-ceo, the-human-cfo, the-human-cto, the-human-cpto and the-human-chro). Load it only when one of those seats points you to a file here; on its own it gives no advice.
license: MIT
metadata:
  author: Jimmy Nguyen
  homepage: https://jimmynguyen.nl
  repository: https://github.com/Stukongeluk/the-human-c-suite
  version: "{version}"
---

# The Human C-Suite library

The five seats share these reference files, so the plugin holds each one once. A seat links to the file it needs: read only that file, and follow the seat's own instructions, not this list.

| File | What it covers |
|---|---|
""" + "\n".join(rows) + "\n"
    return files


def plugin_seat_block_bodies(seat: str) -> dict[str, dict[str, str]]:
    """For each seat file with shared blocks: block -> pointer text (plugin form)."""
    out: dict[str, dict[str, str]] = {}
    for block, targets in manifest()["blocks"].items():
        for rel in targets:
            if rel.split("/", 1)[0] == seat:
                home = BLOCK_HOMES[Path(rel).name]
                out.setdefault(rel, {})[block] = block_pointer(block, home)
    return out


def standalone_seat(seat: str) -> dict[str, str]:
    """A self-contained copy of one seat, by path relative to its folder.

    Shared files go into the seat's references/, shared blocks are written out
    in full, links into the library point at the seat's own copies, and notes
    that only make sense inside the plugin are dropped.
    """
    src = SKILLS / seat
    files: dict[str, str] = {}
    names = shared_names()
    for path in sorted(src.rglob("*")):
        if path.is_dir() or "evals" in path.relative_to(src).parts or path.name in {".DS_Store", "Thumbs.db"}:
            continue
        rel = path.relative_to(src).as_posix()
        text = path.read_text(encoding="utf-8")
        if rel == "SKILL.md":
            text = PLUGIN_ONLY.sub("", text)
            for name in names:
                text = text.replace(f"[library/{name}]", f"[references/{name}]")
                text = text.replace(f"]({LIB_REFS_FROM_SKILL}{name})", f"](references/{name})")
        else:
            for name in names:
                text = text.replace(f"]({LIB_REFS_FROM_REF}{name})", f"]({name})")
        files[rel] = text

    for rel, blocks in plugin_seat_block_bodies(seat).items():
        inner = rel.split("/", 1)[1]
        for block in blocks:
            pattern = block_pattern(block)
            files[inner] = pattern.sub(lambda m: m.group(1) + block_text(block) + m.group(2), files[inner])

    for name, users in manifest()["files"].items():
        if seat in users:
            files[f"references/{name}"] = (SHARED / name).read_text(encoding="utf-8")
    return files


LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")


def broken_links(files: dict[str, str], extra_root: Path | None = None) -> list[str]:
    """Relative links in Markdown files that point at no file in `files`.

    `files` maps posix paths (relative to one root) to text. A link may also
    resolve to a real file under `extra_root`, the folder those paths live in.
    """
    import posixpath

    broken = []
    for rel, text in files.items():
        if not rel.endswith(".md"):
            continue
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("/"):
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target))
            if resolved in files:
                continue
            if extra_root is not None and (extra_root / resolved).exists():
                continue
            broken.append(f"{rel} -> {target}")
    return broken
