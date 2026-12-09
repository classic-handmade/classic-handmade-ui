#!/usr/bin/env sh
# Regenerates every format from skills/classic-handmade-ui/SKILL.md
set -e
cd "$(dirname "$0")"
NAME=classic-handmade-ui
SRC="skills/$NAME/SKILL.md"
DESC=$(sed -n 's/^description: *"\{0,1\}\([^"]*\)"\{0,1\}$/\1/p' "$SRC" | head -1)
BODY=$(mktemp)
awk 'c<2 && /^---$/ {c++; next} c>=2' "$SRC" > "$BODY"
GLOBS='"**/*.{html,css,scss,js,jsx,ts,tsx,vue,svelte}"'

mkdir -p dist/cursor/.cursor/rules dist/windsurf/.windsurf/rules dist/cline/.clinerules \
         dist/copilot/.github/instructions dist/agents-md

{ printf -- "---\ndescription: %s\nglobs: %s\nalwaysApply: false\n---\n" "$DESC" "$GLOBS"; cat "$BODY"; } > "dist/cursor/.cursor/rules/$NAME.mdc"
{ printf -- "---\ntrigger: model_decision\ndescription: %s\n---\n" "$DESC"; cat "$BODY"; } > "dist/windsurf/.windsurf/rules/$NAME.md"
cp "$BODY" "dist/cline/.clinerules/$NAME.md"
{ printf -- "---\napplyTo: %s\n---\n" "$GLOBS"; cat "$BODY"; } > "dist/copilot/.github/instructions/$NAME.instructions.md"
cp "$BODY" dist/agents-md/AGENTS.md
cp "$BODY" GEMINI.md

rm -f "dist/$NAME.skill"
if command -v zip >/dev/null 2>&1; then
  (cd skills && zip -qr "../dist/$NAME.skill" "$NAME")
else
  # Git Bash on Windows has no zip; fall back to Python
  PY=$(command -v python3 || command -v python)
  (cd skills && "$PY" -c 'import sys, zipfile, pathlib
with zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(pathlib.Path(sys.argv[2]).rglob("*")):
        z.write(f, f.as_posix())' "../dist/$NAME.skill" "$NAME")
fi
rm -f "$BODY"
echo "built from $SRC"
