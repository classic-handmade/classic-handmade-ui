# How it compares

Four prompts, each built with no skill, with this skill, with Anthropic's [frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design), with Together AI's [Hallmark](https://github.com/nutlope/hallmark) (commit `04977e1`) and with [ui-craft](https://github.com/educlopez/ui-craft) (commit `3cd65c3`).

![Four prompts across no skill, classic-handmade-ui, frontend-design, Hallmark and ui-craft](images/comparison.jpg)

Rows, top to bottom: a Roman trattoria, a pricing page for a Kenyan invoicing app, a Nairobi law firm, a dashboard for a bakery with four branches. The prompts are in the matching folders under [`examples/`](../examples/). The generated pages are in [`comparison/`](comparison/).

## How it was run

- Every page is the first attempt of Claude Sonnet 5.5 running as a Claude Code subagent on 9 December 2026, in a fresh context, given one prompt.
- Each skill run was told to read that skill's files and follow them, and nothing else. Hallmark runs could also use its own lint and theme scripts, as its process asks. ui-craft asks the user questions before building; its runs were told there was no one to ask and to use its own defaults.
- The no-skill pages are the baselines from `examples/`. The classic-handmade-ui pages are the after pages from `examples/`, built with SKILL.md v1.1.0.
- One run per cell. A second run would come out differently, so treat this as a sample, not a benchmark.
- The author of this skill ran the comparison and wrote the judgements below. The numbers can be checked; the judgements are opinions.

## Numbers

| | No skill | classic-handmade-ui | frontend-design | Hallmark | ui-craft |
|---|---|---|---|---|---|
| Code comments, average per page | 1.0 | **0** | 8.2 | 8.8 | 12.0 |
| Pages that download web fonts | **0 of 4** | **0 of 4** | 4 of 4 | 4 of 4 | 4 of 4 |
| Other tells found by `scripts/tells.py`, all pages | 3 | **0** | 2 | 1 | 3 |
| Fails from Hallmark's `sloplint`, all pages | 59 | 149 | 111 | **0** | 57 |
| Pages that scroll sideways at 360px | **0** | **0** | **0** | **0** | 1 |
| Local terms on the three Kenyan pages | 14 | **34** | 26 | 15 | 23 |

Comments count every `<!--`, `/*` and line-start `//`. Local terms count how many of a fixed list of Kenyan names appear in the visible text: payment and tax words (M-Pesa, Paybill, KSh, KRA, eTIMS, VAT, PAYE), banks, institutions such as the Law Society of Kenya, neighbourhoods and towns, and local foods. The list is in [`scripts/compare.py`](../scripts/compare.py), which produces every number in this table except the 360px one, measured in Chromium.

Each skill wins on its own checker. Hallmark iterates against `sloplint` until it is clean, and this skill was written alongside `tells.py`. Most of this skill's `sloplint` fails are deliberate differences of taste rather than defects: `sloplint` requires every colour to go through a custom property, and it bans letter-spaced capitals, small caps, en dashes in copy, middle-dot separators and a label above a headline, all of which this skill uses on purpose.

## What the pictures show

**No skill.** The trattoria and the law firm are the same page: a full-width coloured band, a serif headline, one small button, then equal boxes. The pricing page is the familiar three cards with the middle one raised.

**classic-handmade-ui.** Four different pages with no comments, no web fonts and the most local detail: a trattoria in poster red and yellow, a pricing page set as a rate card on ruled paper, a law firm with a fee board, a dark bakery dashboard with a chalkboard for the day's takings. None sits on cream paper, which three of four did with v1.0.0 before a rule against it. Its weaknesses show across all 18 examples rather than these four: 8 of 18 pages used a split screen with a fixed coloured panel, and 9 of 18 chose Rockwell with Gill Sans, with a font stack that falls back to Courier New on Windows machines without Office. The law firm here shows that fallback.

**frontend-design.** Bold and varied: a mustard sign for the trattoria, a highlighter on ruled paper for pricing, lilac for the law firm. Every page loads two Google Fonts and carries section comments.

**Hallmark.** The most polished, and the cleanest by its own rules, with good focus and reduced-motion handling. Hallmark deals a theme at random for each project, yet three of its four pages (pricing, law firm, dashboard) share one look: a white page, a large grotesque headline and black pill buttons.

**ui-craft.** Clean, modern product design with careful spacing and states. It is also the closest to the generic look the other skills try to avoid: all four pages are a white or pale page with a bold grotesque headline and a green or dark accent, two headlines underline one word, and the pricing page is three cards with the middle plan raised in a dark box. It wrote the most comments, and its dashboard scrolls sideways by 96px at 360px.

## Reproduce it

Install a skill, give an agent one of the prompts from `examples/*/prompt.txt` in a fresh session, and save what it writes on the first attempt. Run `python3 scripts/tells.py` on the result, and Hallmark's `node skills/hallmark/scripts/sloplint.mjs` if you want its view too. To recompute the table from the pages in [`comparison/`](comparison/), run `python3 scripts/compare.py`, adding `--sloplint path/to/sloplint.mjs` for the Hallmark column. Pull requests with more runs, other models or other skills are welcome, including ones where this skill loses.
