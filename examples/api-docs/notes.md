# Rate-limiting API reference

**Sphere:** Developer tools
**Prompt:** see `prompt.txt`

> **How these were made.** Both pages are the first attempt of Claude Sonnet 5.5 running as a Claude Code subagent in a fresh context, given only `prompt.txt`, on 9 December 2026. `before.html` had no skill loaded. `after.html` was told to read and follow SKILL.md v1.1.0. Neither page was edited, except where noted under "Edits after the run". `reference.html` was written by hand earlier to show what the skill aims for; it is not agent output.

## Choices the agent reported (skill section 2)

| Axis | Choice |
|---|---|
| Personality | Precise, calm, exact, with a little toll-booth attitude |
| Structure | Docs, nav tree, content, sticky code column, with a limit simulator in the middle |
| Navigation | Dark left rail grouped by resource, plus on-this-page contents; a Menu button on small screens |
| Theme | Cool technical neutrals, slate and blue-grey, navy rail and code, hazard amber accent |
| Type pairing | Franklin Gothic grotesque throughout, monospace for code |
| Signature component | "The gate", a lane of 40 request cells driven by limit, burst and window sliders, with a live 429 readout |

## Before
A strong baseline: three-column docs with code samples, required flags and the 409 conflict case. Docs really are this shape, so the after keeps it and differs in detail: a dark code column with tabs, a terser voice and a callout for the conflict.
