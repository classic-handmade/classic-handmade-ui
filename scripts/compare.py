#!/usr/bin/env python3
"""Measures the pages in docs/comparison/ the way docs/COMPARISON.md reports them.

    python3 scripts/compare.py
    python3 scripts/compare.py --sloplint path/to/hallmark/skills/hallmark/scripts/sloplint.mjs

The no-skill column comes from examples/*/before.html. Each other column is a
folder under docs/comparison/ with one page per prompt. Phone-width overflow
is measured separately by scripts/check-overflow.mjs."""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from tells import find_tells

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ["restaurant", "saas-pricing", "law-firm", "sales-dashboard"]
KENYAN = ["saas-pricing", "law-firm", "sales-dashboard"]
LOCAL = [
    "M-Pesa", "Paybill", "Till", "KSh", "Kenya shilling", "KRA", "eTIMS", "PIN", "VAT", "PAYE", "NSSF", "SHIF", "NHIF",
    "Huduma", "Law Society of Kenya", "LSK", "Advocates", "Ardhisasa", "Safaricom", "Equity", "KCB", "Co-op", "Nairobi",
    "Westlands", "Kilimani", "Karen", "CBD", "Upper Hill", "Kiambu", "Mombasa", "Kisumu", "Thika", "Ngong", "Lavington",
    "Parklands", "Eastleigh", "Kileleshwa", "Industrial Area", "Moi Avenue", "Kenyatta", "Mandazi", "Chapati", "Mkate",
    "Uji", "Mahindi", "+254", "Sh", "Kiswahili", "Swahili", "Biashara", "Kazi", "chama", "sacco",
    "Kenya Revenue Authority", "Business Registration Service", "Companies Act", "Data Protection Act",
]
FONTS = r"fonts\.googleapis|fonts\.bunny|@import\s+url|@font-face[^}]*url\(|use\.typekit|rsms\.me"


def page(column, prompt):
    if column == "no skill":
        return ROOT / "examples" / prompt / "before.html"
    return ROOT / "docs" / "comparison" / column / f"{prompt}.html"


def comments(text):
    return len(re.findall(r"<!--|/\*", text)) + len(re.findall(r"(?m)^\s*//", text))


def other_tells(text):
    return sum(1 for _, name in find_tells(text) if name != "comment")


def local_terms(text):
    visible = re.sub(r"<style.*?</style>|<script.*?</script>|<[^>]+>", " ", text, flags=re.S)
    return {t for t in LOCAL if re.search(r"(?<![A-Za-z])" + re.escape(t) + r"(?![A-Za-z])", visible)}


def sloplint_fails(lint, path):
    with tempfile.TemporaryDirectory() as work:
        shutil.copyfile(path, Path(work) / "page.html")
        run = subprocess.run(["node", lint, "./page.html"], cwd=work, capture_output=True, encoding="utf-8", errors="replace")
    return len(re.findall(r"(?m)^\s*FAIL\b", (run.stdout or "") + (run.stderr or "")))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sloplint", help="path to Hallmark's sloplint.mjs, to add its fail count")
    args = parser.parse_args()

    folders = sorted(p.name for p in (ROOT / "docs" / "comparison").iterdir() if p.is_dir())
    columns = ["no skill"] + sorted(folders, key=lambda name: name != "ours")
    for column in columns:
        texts = {p: page(column, p).read_text(encoding="utf-8") for p in PROMPTS}
        row = [
            f"{column:16}",
            f"comments/page {sum(map(comments, texts.values())) / len(PROMPTS):4.1f}",
            f"web fonts {sum(bool(re.search(FONTS, t)) for t in texts.values())} of {len(PROMPTS)}",
            f"other tells {sum(map(other_tells, texts.values()))}",
            f"local terms {sum(len(local_terms(texts[p])) for p in KENYAN)}",
        ]
        if args.sloplint:
            row.append(f"sloplint fails {sum(sloplint_fails(args.sloplint, page(column, p)) for p in PROMPTS)}")
        print("  ".join(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
