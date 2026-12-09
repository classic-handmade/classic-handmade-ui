#!/usr/bin/env sh
# Usage: ./install.sh <target> [project-dir]
# targets: claude, claude-project, cursor, windsurf, cline, copilot, agents, gemini, all
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
T="${1:-}"; DIR="${2:-.}"
NAME=classic-handmade-ui

case "$T" in
  claude)         mkdir -p "$HOME/.claude/skills/$NAME" && cp "$SRC/skills/$NAME/SKILL.md" "$HOME/.claude/skills/$NAME/" ;;
  claude-project) mkdir -p "$DIR/.claude/skills/$NAME" && cp "$SRC/skills/$NAME/SKILL.md" "$DIR/.claude/skills/$NAME/" ;;
  cursor)   mkdir -p "$DIR/.cursor/rules" && cp "$SRC/dist/cursor/.cursor/rules/$NAME.mdc" "$DIR/.cursor/rules/" ;;
  windsurf) mkdir -p "$DIR/.windsurf/rules" && cp "$SRC/dist/windsurf/.windsurf/rules/$NAME.md" "$DIR/.windsurf/rules/" ;;
  cline)    mkdir -p "$DIR/.clinerules" && cp "$SRC/dist/cline/.clinerules/$NAME.md" "$DIR/.clinerules/" ;;
  copilot)  mkdir -p "$DIR/.github/instructions" && cp "$SRC/dist/copilot/.github/instructions/$NAME.instructions.md" "$DIR/.github/instructions/" ;;
  agents)   # appends so an existing AGENTS.md is kept
            { echo; cat "$SRC/dist/agents-md/AGENTS.md"; } >> "$DIR/AGENTS.md" ;;
  gemini)   mkdir -p "$HOME/.gemini/extensions/$NAME" && cp "$SRC/gemini-extension.json" "$SRC/GEMINI.md" "$HOME/.gemini/extensions/$NAME/" ;;
  all)      for t in claude-project cursor windsurf cline copilot agents; do "$0" "$t" "$DIR"; done ;;
  *) echo "usage: $0 {claude|claude-project|cursor|windsurf|cline|copilot|agents|gemini|all} [project-dir]"; exit 1 ;;
esac
echo "installed $NAME for $T"
