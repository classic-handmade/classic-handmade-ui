# Railway component sheet

**Sphere:** Design system
**Prompt:** see `prompt.txt`

> **How these were made.** Both pages are the first attempt of Claude Sonnet 5.5 running as a Claude Code subagent in a fresh context, given only `prompt.txt`, on 9 December 2026. `before.html` had no skill loaded. `after.html` was told to read and follow SKILL.md v1.1.0. Neither page was edited, except where noted under "Edits after the run". `reference.html` was written by hand earlier to show what the skill aims for; it is not agent output.

## Choices the agent reported (skill section 2)

| Axis | Choice |
|---|---|
| Personality | Sturdy, exact, warm |
| Structure | Directory/table-first sheet, with a live departures board as the centrepiece |
| Navigation | Station-sign masthead with links beneath, current page marked by a laterite underline |
| Theme | Laterite red and signal yellow on cool grey paper, ink-black departures board in amber |
| Type pairing | Rockwell-style slab with Gill Sans, monospace for times |
| Signature component | Boarding-pass ticket card with a perforated stub and a stop-by-stop route line |

## Edits after the run

Eight CSS comments that labelled sections (`/* buttons */`, `/* footer */` and so on) were deleted. Nothing else was changed.

## Before
Green navigation and a long column of components in `system-ui` with 8px corners, each section introduced by a comment. The components work but could belong to any brand.
