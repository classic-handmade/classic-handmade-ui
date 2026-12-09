#!/usr/bin/env python3
"""Checks every example is complete and that its after page passes tells.py."""
import sys
from pathlib import Path

from tells import find_tells, missing_basics

ROOT = Path(__file__).resolve().parent.parent / "examples"
FILES = ["prompt.txt", "notes.md", "before.html", "after.html", "before.png", "after.png"]


def main():
    problems = []
    examples = sorted(p for p in ROOT.iterdir() if p.is_dir())
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    for ex in examples:
        for name in FILES:
            if not (ex / name).exists():
                problems.append(f"{ex.name}: missing {name}")
        after = ex / "after.html"
        if after.exists():
            html = after.read_text(encoding="utf-8")
            problems += [f"{ex.name}/after.html:{n}: {tell}" for n, tell in find_tells(html)]
            problems += [f"{ex.name}/after.html: no {name}" for name in missing_basics(html)]
        if f"]({ex.name}/)" not in index:
            problems.append(f"{ex.name}: not listed in examples/README.md")

    for p in problems:
        print(p)
    print(f"{len(examples)} examples checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
