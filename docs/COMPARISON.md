# How it compares

Four prompts, each built with no skill, with this skill, with Anthropic's [frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) and with Together AI's [Hallmark](https://github.com/nutlope/hallmark) (commit `04977e1`).

![Four prompts across no skill, classic-handmade-ui, frontend-design and Hallmark](images/comparison.jpg)

Rows, top to bottom: a Roman trattoria, a pricing page for a Kenyan invoicing app, a Nairobi law firm, a dashboard for a bakery with four branches. The prompts are in the matching folders under [`examples/`](../examples/). The generated pages are in [`comparison/`](comparison/).

## How it was run

- Every page is the first attempt of Claude Sonnet 5.5 running as a Claude Code subagent on 9 December 2026, in a fresh context, given one prompt.
- Each skill run was told to read that skill's files and follow them, and nothing else. Hallmark runs could also use its own lint and theme scripts, as its process asks.
- The no-skill pages are the baselines from `examples/`.
- Five runs (four Hallmark, one frontend-design) hit a usage limit after writing their page and were resumed to finish their process.
- One run per cell. A second run would come out differently, so treat this as a sample, not a benchmark.
- The author of this skill ran the comparison and wrote the judgements below. The numbers can be checked; the judgements are opinions.

## Numbers

| | No skill | classic-handmade-ui | frontend-design | Hallmark |
|---|---|---|---|---|
| Code comments, average per page | 0 | **0** | 7.3 | 8.8 |
| Pages that download web fonts | 0 of 4 | **0 of 4** | 4 of 4 | 4 of 4 |
| Tells found by `scripts/tells.py`, all pages, comments excluded | 3 | **0** | 2 | 1 |
| Fails from Hallmark's `sloplint`, all pages | 59 | 145 | 111 | **0** |
| Pages that scroll sideways at 360px | **0** | 1 | **0** | **0** |
| Distinct local references on the three Kenyan pages (M-Pesa, KRA, KSh, neighbourhoods...) | 9 | **19** | 17 | 11 |

Each skill wins on its own checker. Hallmark iterates against `sloplint` until it is clean, and this skill was written alongside `tells.py`. Most of this skill's `sloplint` fails are deliberate differences of taste rather than defects: `sloplint` requires every colour to go through a custom property (95 of the 145), and it bans letter-spaced capitals, small caps, en dashes in copy, middle-dot separators and a label above a headline, all of which this skill uses on purpose. The real defects it found here were one `width` transition and no `overflow-x: clip`.

## What the pictures show

**No skill.** The trattoria and the law firm are the same page: a full-width coloured band, a serif headline, one small button, then equal boxes. The pricing page is the familiar three cards with the middle one raised.

**classic-handmade-ui.** Four different structures: a menu card on a tablecloth, a pricing table on ruled ledger paper, a law firm set out as a document with a contents rail, a dashboard called "The Daybook". It wrote no comments and loaded no fonts. Its weakness: three of the four sit on cream paper with serif or typewriter type, so the skill varies structure better than it varies theme. The dashboard also scrolls sideways at 360px. Both led to new rules in [`SKILL.md`](../skills/classic-handmade-ui/SKILL.md): keep paper themes to every other project, and check the widest elements at 360px before finishing.

**frontend-design.** Bold and varied: a mustard sign for the trattoria, a highlighter on ruled paper for pricing, lilac for the law firm. It is the closest to this skill in variety. Every page loads two Google Fonts and carries section comments.

**Hallmark.** The most polished and the cleanest by its own rules, with good focus and reduced-motion handling. Hallmark deals a theme at random for each project, yet three of its four pages (pricing, law firm, dashboard) share one look: a white page, a large grotesque headline and black pill buttons. The trattoria is the exception.

## Reproduce it

Install a skill, give an agent one of the prompts from `examples/*/prompt.txt` in a fresh session, and save what it writes on the first attempt. Run `python3 scripts/tells.py` on the result, and Hallmark's `node skills/hallmark/scripts/sloplint.mjs` if you want its view too. Pull requests with more runs, other models or other skills are welcome, including ones where this skill loses.
