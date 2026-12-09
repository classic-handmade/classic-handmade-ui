# Rate-limiting API reference

**Sphere:** Developer tools
**Prompt:** see `prompt.txt`

> **How these were made.** `before.html` is the unedited output of Claude Sonnet 5.5 running as a Claude Code subagent with no skill loaded, given only `prompt.txt`, first attempt, 9 December 2026. `after.html` was written to show the skill applied and checked in a browser at 1280px and 390px; it is not single-shot agent output.

## Choices made (skill section 2)

| Axis | Choice |
|---|---|
| Personality | Precise, calm, technical |
| Structure | Docs: nav tree, content, code column |
| Navigation | Top bar plus table of contents |
| Theme | Cool neutrals with teal and amber, dark code panel |
| Type | Source Sans + Fira Mono |
| Signature component | Parameter table with required flags and tabbed code samples |

## Before
A strong baseline: three-column docs with code samples, required flags and the 409 conflict case. Docs really are this shape, so the after keeps it and differs in detail: a dark code column with tabs, a terser voice and a callout for the conflict.
