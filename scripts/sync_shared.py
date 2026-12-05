#!/usr/bin/env python3
"""Build the shared library skill and the block pointers from shared/.

Inside the plugin, the reference files and evidence blocks that the seats share
live once, in the library skill (plugins/the-human-c-suite/skills/
the-human-c-suite-library/), and each seat links to them there. This keeps the
plugin under the Claude plugin directory's 500 KiB text limit. The canonical
text lives in shared/. scripts/layout.py explains both layouts; the release
zips get standalone seats with full copies (scripts/package_skills.py).

    python3 scripts/sync_shared.py          # update the library and the seats
    python3 scripts/sync_shared.py --check  # exit 1 if anything is out of date
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

ROOT = layout.ROOT


def main() -> int:
    check = "--check" in sys.argv
    stale: list[str] = []

    # 1. The library skill: exactly these files, nothing else.
    expected = layout.library_files()
    for rel, text in expected.items():
        target = layout.LIB / rel
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            stale.append(str(target.relative_to(ROOT)))
            if not check:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
    if layout.LIB.exists():
        for path in sorted(layout.LIB.rglob("*")):
            if path.is_file() and path.relative_to(layout.LIB).as_posix() not in expected:
                stale.append(f"{path.relative_to(ROOT)} (not part of the library)")
                if not check:
                    path.unlink()

    # 2. Each seat: shared blocks hold a pointer to the library, and no seat keeps
    #    its own copy of a shared file.
    for seat in layout.seats():
        for rel, blocks in layout.plugin_seat_block_bodies(seat).items():
            target = layout.SKILLS / rel
            text = target.read_text(encoding="utf-8")
            new = text
            for block, body in blocks.items():
                pattern = layout.block_pattern(block)
                if not pattern.search(new):
                    print(f"missing block '{block}' in {rel}", file=sys.stderr)
                    return 1
                new = pattern.sub(lambda m: m.group(1) + body + m.group(2), new)
            if new != text:
                stale.append(str(target.relative_to(ROOT)))
                if not check:
                    target.write_text(new, encoding="utf-8")
        for name in layout.shared_names():
            copy = layout.SKILLS / seat / "references" / name
            if copy.exists():
                stale.append(f"{copy.relative_to(ROOT)} (shared files live in the library)")
                if not check:
                    copy.unlink()

    if stale:
        print(("Out of date:\n  " if check else "Updated:\n  ") + "\n  ".join(stale))
        return 1 if check else 0
    print("The library and the seats are in sync with shared/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
