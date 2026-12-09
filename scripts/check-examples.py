#!/usr/bin/env python3
"""Checks every example: the "after" page must be free of the AI tells listed in
section 4 of SKILL.md and of comments, and the "before" page must still show them."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "examples"
FILES = ["prompt.txt", "notes.md", "before.html", "after.html", "before.png", "after.png"]

TELLS = {
    "comment": r"<!--|/\*|^\s*//",
    "gradient text": r"background-clip:\s*text",
    "backdrop blur": r"backdrop-filter",
    "hover lift": r":hover[^{]*\{[^}]*translateY\(-",
    "pill radius": r"border-radius:\s*(999|9999|50)px",
    "big soft shadow": r"box-shadow:[^;]*\b[2-9]\dpx\s+[4-9]\dpx",
    "default font": r"font-family:[^;]*\b(Inter|Poppins)\b|fonts\.googleapis\.com",
    "purple": r"#(8b5cf6|a78bfa|7c3aed|6d28d9|6366f1|818cf8|c4b5fd|a855f7|ec4899)\b",
    "emoji": "[\U0001F300-\U0001FAFF✨]",
    "filler copy": r"\b(unlock|elevate|seamless(ly)?|supercharge|effortless(ly)?|next-gen|cutting-edge|world-class|get started today)\b",
    "lorem ipsum": r"\blorem ipsum\b",
}

REQUIRED = {
    "viewport meta": r'<meta name="viewport"',
    "lang attribute": r'<html lang="',
    "focus style": r":focus",
    "media query": r"@media",
}


def text_of(path):
    return path.read_text(encoding="utf-8")


def tells_in(html):
    return [name for name, rx in TELLS.items() if re.search(rx, html, re.I | re.M)]


def main():
    problems = []
    examples = sorted(p for p in ROOT.iterdir() if p.is_dir())
    for ex in examples:
        for name in FILES:
            if not (ex / name).exists():
                problems.append(f"{ex.name}: missing {name}")
        after, before = ex / "after.html", ex / "before.html"
        if after.exists():
            html = text_of(after)
            for tell in tells_in(html):
                problems.append(f"{ex.name}/after.html: {tell}")
            for name, rx in REQUIRED.items():
                if not re.search(rx, html):
                    problems.append(f"{ex.name}/after.html: no {name}")
        if before.exists() and len(tells_in(text_of(before))) < 4:
            problems.append(f"{ex.name}/before.html: should show the generic template's tells")
        if f"]({ex.name}/)" not in text_of(ROOT / "README.md"):
            problems.append(f"{ex.name}: not listed in examples/README.md")

    for p in problems:
        print(p)
    print(f"{len(examples)} examples checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
