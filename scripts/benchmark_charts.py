#!/usr/bin/env python3
"""Draw the benchmark charts in the README from the README's own tables.

The tables under "Does it help?" are the source, so the charts can't say something else.
Writes media/bench-*.svg in a light and a dark version.

Usage: python3 scripts/benchmark_charts.py          # write the charts
       python3 scripts/benchmark_charts.py --check  # fail if they're out of date
"""
import pathlib
import re
import sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEMES = {
    "light": dict(ink="#191919", soft="#666666", grid="#e4e4e4", ours="#257de0", other="#a3a3a3"),
    "dark": dict(ink="#efefef", soft="#a8a8a8", grid="#33383f", ours="#338ced", other="#7f868e"),
}
W = 680
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def table(text, first_header):
    """Rows of the first Markdown table whose header starts with first_header."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(f"| {first_header} |"))
    rows = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows[0], rows[2:]


def text(x, y, s, fill, size=16, anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')


def svg(height, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" '
            f'role="img" aria-label="{escape(title + ". " + desc, quote=True)}" font-family="{FONT}">\n'
            f'<title>{escape(title)}</title>\n' + "\n".join(body) + "\n</svg>\n")


def bar(x, y, w, h, fill):
    r = 4
    return f'<path d="M{x},{y}h{w - r:.1f}a{r},{r} 0 0 1 {r},{r}v{h - 2 * r}a{r},{r} 0 0 1 -{r},{r}h-{w - r:.1f}z" fill="{fill}"/>'


def with_without(readme, t):
    header, rows = table(readme, "Test")
    totals = []
    for col, model in enumerate(header[1:], 1):
        got = [re.match(r"(\d+) vs (\d+) of (\d+)", r[col]) for r in rows]
        got = [tuple(map(int, m.groups())) for m in got if m]
        totals.append((model, *(sum(g[i] for g in got) for i in range(3))))
    title = "Checks passed, with a seat and without"
    x0, full = 178, 400
    out = [text(0, 22, title, t["ink"], 19, weight=600),
           f'<rect x="0" y="40" width="13" height="13" rx="3" fill="{t["ours"]}"/>', text(20, 52, "With a seat", t["ink"], 15),
           f'<rect x="126" y="40" width="13" height="13" rx="3" fill="{t["other"]}"/>', text(146, 52, "Same model, no skill", t["ink"], 15)]
    y, desc = 78, []
    for model, a, b, n in totals:
        out.append(text(0, y + 27, model, t["ink"], 16))
        for k, (v, fill, weight) in enumerate(((a, t["ours"], 600), (b, t["other"], 400))):
            yy = y + k * 22
            w = full * v / n
            out.append(bar(x0, yy, w, 20, fill))
            out.append(text(x0 + w + 8, yy + 15.5, f"{100 * v / n:.0f}%", t["ink"], 16, weight=weight))
        desc.append(f"{model}: {100 * a / n:.0f}% with, {100 * b / n:.0f}% without")
        y += 62
    n = [r[3] for r in totals]
    out.append(f'<path d="M{x0},72V{y - 12}" stroke="{t["soft"]}" stroke-width="1"/>')
    out.append(text(0, y + 10, f"All tests in the table added up: {min(n)} to {max(n)} checks per model. The models didn't all", t["soft"], 14))
    out.append(text(0, y + 29, "get the same tests, so compare within a model, not between them.", t["soft"], 14))
    return svg(y + 40, title, "; ".join(desc), out)


def against(readme, t):
    header, rows = table(readme, "Seat and cases")
    title = "Overall quality, 1 to 10, against another skill set"
    x0, x1 = 178, 640
    pos = lambda v: x0 + (x1 - x0) * (v - 4) / 6
    out = [text(0, 22, title, t["ink"], 19, weight=600),
           f'<circle cx="7" cy="47" r="7" fill="{t["ours"]}"/>', text(20, 52, "The Human C-Suite", t["ink"], 15),
           f'<circle cx="183" cy="47" r="7" fill="{t["other"]}"/>', text(196, 52, "claude-skills advisor", t["ink"], 15)]
    y, desc = 92, []
    for col, model in enumerate(header[1:], 1):
        out.append(text(0, y, model, t["ink"], 16, weight=600))
        top, y = y + 12, y + 34
        body = []
        for r in rows:
            a, b = map(float, re.search(r"\(([\d.]+) vs ([\d.]+)\)", r[col]).groups())
            name = r[0].split(",")[0]
            body += [text(0, y + 5.5, name, t["ink"], 16),
                     f'<path d="M{pos(b):.1f},{y}H{pos(a):.1f}" stroke="{t["other"]}" stroke-width="2"/>',
                     f'<circle cx="{pos(b):.1f}" cy="{y}" r="7" fill="{t["other"]}"/>',
                     f'<circle cx="{pos(a):.1f}" cy="{y}" r="7" fill="{t["ours"]}"/>',
                     text(pos(b) - 13, y + 5.5, f"{b:.1f}", t["soft"], 15, "end"),
                     text(pos(a) + 13, y + 5.5, f"{a:.1f}", t["ink"], 15, weight=600)]
            desc.append(f"{model} {name}: {a} vs {b}")
            y += 32
        bottom = y - 14
        for v in (4, 6, 8, 10):
            out.append(f'<path d="M{pos(v):.1f},{top}V{bottom}" stroke="{t["grid"]}" stroke-width="1"/>')
            out.append(text(pos(v), bottom + 17, str(v), t["soft"], 13, "middle"))
        out += body
        y = bottom + 54
    out.append(text(0, y - 14, "The scale starts at 4. Graded blind, on cases and checks we wrote ourselves.", t["soft"], 14))
    return svg(y - 2, title, "; ".join(desc), out)


def side_by_side(readme, t):
    """The newest version against the one before it: which answer did the graders prefer?"""
    header, rows = table(readme, "Judged on")
    new, old = header[1].split()[0], header[3].split()[0]
    title = f"Version {new} against {old}, side by side"
    tie = t["grid"]
    out = [text(0, 22, title, t["ink"], 19, weight=600)]
    for x, fill, label in ((0, t["ours"], f"{new} better"), (126, tie, "About the same"), (276, t["other"], f"{old} better")):
        out.append(f'<rect x="{x}" y="40" width="13" height="13" rx="3" fill="{fill}"/>')
        out.append(text(x + 20, 52, label, t["ink"], 15))
    x0, full, y, desc = 178, 460, 78, []
    for r in rows:
        counts = [int(c) for c in r[1:4]]
        n, x = sum(counts), x0
        out.append(text(0, y + 18, r[0], t["ink"], 16))
        for v, fill, ink in zip(counts, (t["ours"], tie, t["other"]), ("#ffffff", t["ink"], "#191919")):
            if v:
                w = full * v / n
                out.append(f'<rect x="{x:.1f}" y="{y}" width="{w - 2:.1f}" height="26" rx="4" fill="{fill}"/>')
                out.append(text(x + (w - 2) / 2, y + 18.5, str(v), ink, 15, "middle", 600))
                x += w
        desc.append(f"{r[0]}: {counts[0]} better, {counts[1]} the same, {counts[2]} worse")
        y += 38
    out.append(text(0, y + 14, f"{n} pairs of answers, on three Claude and three Gemini models. The graders didn't", t["soft"], 14))
    out.append(text(0, y + 33, "know which version wrote which answer.", t["soft"], 14))
    return svg(y + 44, title, "; ".join(desc), out)


def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    stale = []
    for name, draw in (("bench-with-without", with_without), ("bench-against", against), ("bench-latest", side_by_side)):
        for theme, t in THEMES.items():
            path = ROOT / "media" / f"{name}-{theme}.svg"
            new = draw(readme, t)
            if "--check" in sys.argv:
                if not path.exists() or path.read_text(encoding="utf-8") != new:
                    stale.append(path.name)
            else:
                path.write_text(new, encoding="utf-8")
                print(f"wrote media/{path.name}")
    if stale:
        print("Out of date, run python3 scripts/benchmark_charts.py: " + ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
