#!/usr/bin/env python3
"""Package each skill and the full C-Suite into clean, upload-ready zip archives.

Each seat is packaged standalone: inside the plugin the seats share one library
skill, but a zip holds a full copy of the shared files the seat uses (see
scripts/layout.py), so it can be uploaded directly to Claude apps
(Customize > Skills) or unzipped into an agent's skills folder (such as
.agents/skills/ in Antigravity or ~/.claude/skills/ in Claude Code).

Usage:
    python3 scripts/package_skills.py                # writes into dist/
    python3 scripts/package_skills.py --out build/
"""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
SKILLS_DIR = ROOT / "plugins" / "the-human-c-suite" / "skills"

def read_version() -> str:
    return str(layout.plugin_version())


def seat_entries(seat: str) -> list[tuple[str, str]]:
    """(archive path, text) pairs for a standalone seat, in sorted order."""
    files = layout.standalone_seat(seat)
    return [(f"{seat}/{rel}", files[rel]) for rel in sorted(files)]


def write_zip(zip_path: Path, entries: list[tuple[str, str]]) -> None:
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for arcname, text in entries:
            info = zipfile.ZipInfo(arcname, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, text.encode("utf-8"), compresslevel=9)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Build release zip archives for all skills.")
    parser.add_argument("--out", default="dist", help="Output directory (default: dist)")
    parser.add_argument("--version", help="Override version string (default: marketplace.json)")
    args = parser.parse_args()

    version = (args.version or read_version()).lstrip("v")
    out_dir = Path(args.out)
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    seats = layout.seats()
    if not seats:
        print(f"No seats found under {layout.SKILLS.relative_to(ROOT)}/", file=sys.stderr)
        return 1

    created: list[Path] = []
    bundle_entries: list[tuple[str, str]] = []

    for seat in seats:
        entries = seat_entries(seat)
        broken = layout.broken_links(dict((a.split("/", 1)[1], x) for a, x in entries))
        if broken:
            print(f"{seat}: broken links in the standalone copy:\n  " + "\n  ".join(broken), file=sys.stderr)
            return 1
        zip_path = out_dir / f"{seat}-v{version}.zip"
        write_zip(zip_path, entries)
        created.append(zip_path)
        bundle_entries.extend(entries)

    bundle_path = out_dir / f"the-human-c-suite-v{version}.zip"
    write_zip(bundle_path, bundle_entries)
    created.append(bundle_path)

    checksum_lines = [f"{sha256_file(p)}  {p.name}" for p in created]
    checksums_path = out_dir / "SHA256SUMS.txt"
    checksums_path.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")

    for path in created:
        size_kb = path.stat().st_size / 1024
        print(f"  {path.name} ({size_kb:.1f} KB)")
    print(f"  {checksums_path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
