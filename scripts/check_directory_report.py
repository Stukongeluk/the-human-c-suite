#!/usr/bin/env python3
"""Fail on anything in a `claude plugin validate --profile directory --strict --json` report,
except ICON_MISSING.

The plugin carries no image: its listing icon is managed in the Claude developer portal, and
the directory refused a version with an icon file it didn't need. Every other warning or error
still fails the build.

Usage: python3 scripts/check_directory_report.py directory-report.json
"""
import json
import sys

ALLOWED = {"ICON_MISSING"}


def main(path: str) -> int:
    try:
        with open(path, encoding="utf-8") as f:
            report = json.load(f)
    except (OSError, ValueError) as e:
        print(f"Could not read the validator's report {path}: {e}")
        return 1

    problems = []
    for part in [report.get("manifest") or {}] + list(report.get("contents") or []):
        for kind in ("errors", "warnings"):
            for item in part.get(kind) or []:
                problems.append(f"{kind[:-1]}: {item}")

    directory = report.get("directory") or {}
    for finding in directory.get("findings") or []:
        if finding.get("code") not in ALLOWED:
            problems.append(f"{finding.get('severity')} {finding.get('code')}: {finding.get('message')}")
    for item in directory.get("undecided") or []:
        problems.append(f"undecided: {item}")
    if directory.get("incomplete"):
        problems.append("the directory checks could not all run (incomplete)")

    if problems:
        print("Plugin directory check failed:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("Plugin directory check passed (strict, ICON_MISSING allowed).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "directory-report.json"))
