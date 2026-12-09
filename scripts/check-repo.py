#!/usr/bin/env python3
"""Checks that the manifests, versions, changelog, skill frontmatter and
relative Markdown links agree with each other.

    python3 scripts/check-repo.py

Prints each problem and exits with 1 if it found any."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "classic-handmade-ui"
SKILL = ROOT / "skills" / NAME / "SKILL.md"
SKIP = {".git", "node_modules", "dist"}


def load(path):
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8")), None
    except (OSError, ValueError) as error:
        return None, f"{path}: {error}"


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip('"')
    return fields


def check_manifests():
    problems = []
    plugin, error = load(".claude-plugin/plugin.json")
    market, error2 = load(".claude-plugin/marketplace.json")
    gemini, error3 = load("gemini-extension.json")
    problems += [e for e in (error, error2, error3) if e]
    if problems:
        return problems, None

    entry = next((p for p in market.get("plugins", []) if p.get("name") == NAME), None)
    if entry is None:
        problems.append(f"marketplace.json: no plugin named {NAME}")
    for label, data in (("plugin.json", plugin), ("gemini-extension.json", gemini)):
        if data.get("name") != NAME:
            problems.append(f"{label}: name should be {NAME}")

    versions = {
        "plugin.json": plugin.get("version"),
        "marketplace.json": entry and entry.get("version"),
        "gemini-extension.json": gemini.get("version"),
    }
    if len(set(versions.values())) != 1:
        found = ", ".join(f"{k} {v}" for k, v in versions.items())
        problems.append(f"versions differ: {found}")
    version = versions["plugin.json"]
    if version and not re.fullmatch(r"\d+\.\d+\.\d+", version):
        problems.append(f"plugin.json: version {version} is not X.Y.Z")
    return problems, version


def check_changelog(version):
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    problems = []
    if version and f"## [{version}]" not in changelog:
        problems.append(f"CHANGELOG.md: no section for {version}")
    if version and f"[{version}]: " not in changelog:
        problems.append(f"CHANGELOG.md: no link for [{version}] at the bottom")
    return problems


def check_skill():
    fields = frontmatter(SKILL.read_text(encoding="utf-8"))
    if fields is None:
        return ["SKILL.md: must start with --- frontmatter ---"]
    problems = []
    if fields.get("name") != NAME:
        problems.append(f"SKILL.md: name should be {NAME}, the folder name")
    description = fields.get("description", "")
    if not description:
        problems.append("SKILL.md: description is missing")
    elif len(description) > 1024:
        problems.append(f"SKILL.md: description is {len(description)} characters, the limit is 1024")
    return problems


def markdown_files():
    for path in ROOT.rglob("*.md"):
        if not SKIP.intersection(path.relative_to(ROOT).parts):
            yield path


def check_links():
    problems = []
    link = re.compile(r"\]\(([^)\s]+)\)")
    for path in markdown_files():
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
        for target in link.findall(text):
            if re.match(r"[a-z]+:|#", target):
                continue
            target = target.split("#")[0]
            if not (path.parent / target).exists():
                problems.append(f"{path.relative_to(ROOT).as_posix()}: broken link {target}")
    return problems


def main():
    problems, version = check_manifests()
    problems += check_changelog(version)
    problems += check_skill()
    problems += check_links()
    for problem in problems:
        print(problem)
    print(f"version {version}, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
