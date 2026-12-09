#!/usr/bin/env python3
"""Finds the AI tells from section 4 of SKILL.md in HTML, CSS, JS and JSX files.

    python3 scripts/tells.py page.html src/styles.css src/App.jsx

Prints each tell with its line number and exits with 1 if it found any.
Full HTML documents are also checked for a viewport tag, a focus style and
a media query. It is a quick screen, not a judge of taste: a clean result
means the obvious tells are gone, not that the page is good."""
import re
import sys
from pathlib import Path

TELLS = {
    "comment": r"<!--|/\*|^\s*//",
    "gradient text": r"background-clip:\s*text|bg-clip-text",
    "backdrop blur": r"backdrop-filter|backdrop-blur",
    "hover lift": r":hover[^{]*\{[^}]*translateY\(-|hover:-translate-y",
    "pill radius": r"border-radius:\s*(999|9999)px|rounded-full",
    "big soft shadow": r"box-shadow:[^;]*\b[2-9]\dpx\s+[4-9]\dpx|shadow-(2xl|xl)\b",
    "default font": r"font-family:[^;]*\b(Inter|Poppins)\b|family=(Inter|Poppins)",
    "purple": r"#(8b5cf6|a78bfa|7c3aed|6d28d9|6366f1|818cf8|4f46e5|c4b5fd|a855f7|ec4899)\b|\b(violet|indigo|purple)-[1-9]00\b",
    "emoji": "[\U0001F300-\U0001FAFF✨]",
    "filler copy": r"\b(unlock|elevate|seamless(ly)?|supercharge|effortless(ly)?|next-gen|cutting-edge|world-class|get started today)\b",
    "lorem ipsum": r"\blorem ipsum\b",
}

REQUIRED = {
    "viewport meta tag": r'<meta name="viewport"',
    "focus style": r":focus",
    "media query": r"@media",
}


def find_tells(text):
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in TELLS.items():
            if re.search(rx, line, re.I):
                found.append((n, name))
    return found


def missing_basics(text):
    if not re.search(r"<html", text, re.I):
        return []
    return [name for name, rx in REQUIRED.items() if not re.search(rx, text)]


def main(paths):
    if not paths:
        print(__doc__.strip())
        return 2
    total = 0
    for path in paths:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
        for n, name in find_tells(text):
            print(f"{path}:{n}: {name}")
            total += 1
        for name in missing_basics(text):
            print(f"{path}: no {name}")
            total += 1
    print(f"{len(paths)} file(s), {total} problem(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
