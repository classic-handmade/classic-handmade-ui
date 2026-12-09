# Long-form dispatch

**Sphere:** Publishing
**Prompt:** see `prompt.txt`

> **How these were made.** Both pages are the first attempt of Claude Sonnet 5.5 running as a Claude Code subagent in a fresh context, given only `prompt.txt`, on 9 December 2026. `before.html` had no skill loaded. `after.html` was told to read and follow SKILL.md v1.1.0. Neither page was edited, except where noted under "Edits after the run". `reference.html` was written by hand earlier to show what the skill aims for; it is not agent output.

## Choices the agent reported (skill section 2)

| Axis | Choice |
|---|---|
| Personality | Patient, grounded, weathered |
| Structure | Editorial, masthead and single reading column with sticky margin notes |
| Navigation | Masthead with section links beneath |
| Theme | Dark red-soil brown with maize yellow and rain grey-blue |
| Type pairing | Rockwell slab with Gill Sans |
| Signature component | Weekly rainfall gauge, a hand-built bar chart of 2026 against the usual week, with a table fallback |

## Edits after the run

The script declared `const top`, which clashes with the browser's `window.top` and stopped the whole script from running. It was renamed to `chartMax`. Nothing else was changed.

## Before
The strongest baseline: cream page, Georgia headline, a drop cap. It is also the shape the model uses for every editorial request, so it reads as a template rather than this magazine.
