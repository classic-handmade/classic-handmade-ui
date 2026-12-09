# classic-handmade-ui

[![check](https://github.com/classic-handmade/classic-handmade-ui/actions/workflows/check.yml/badge.svg)](https://github.com/classic-handmade/classic-handmade-ui/actions/workflows/check.yml)
[![release](https://img.shields.io/github/v/release/classic-handmade/classic-handmade-ui)](https://github.com/classic-handmade/classic-handmade-ui/releases/latest)
[![license](https://img.shields.io/github/license/classic-handmade/classic-handmade-ui)](LICENSE)

A skill for AI coding agents that does two things most design skills don't:

1. **It makes every project different.** Other anti-slop rules stop sameness within one page. This one also stops the agent reusing a structure, theme or typeface from one product to the next, so a bakery, a law firm and a radio app come out as three different designs.
2. **It makes the code look human-written.** No comment over every block, no utility soup, no wrapper divs or habitual ARIA, no token system bigger than the page. Plain CSS grouped by page area, short class names, semantic HTML.

![Without the skill: eighteen products, one quiet template](examples/gallery-before.png)

![With the skill: eighteen products, eighteen designs](examples/gallery-after.png)

Both images are real agent output. Each page is the first attempt of Claude Sonnet 5.5, given the same one-line prompt, once with no skill and once with this skill loaded. Without it, most of the pages are the same page: `system-ui` text, a Georgia headline on a dark band over cream, one small button, then rows of equal bordered boxes. With it, every page has its own structure, palette and a component built for that product, with no code comments and no web fonts.

The skill's own runs have habits too. 8 of the 18 used a split screen with a coloured side panel, 9 used Rockwell with Gill Sans, two wrote CSS comments the skill forbids, and one shipped a script error. Those findings became the rules in version 1.2. How each pair was made, and every fix, is written down in [examples/](examples/).

## What it does differently

Before writing any code, the agent picks a page structure, navigation, theme, type pairing and one signature component to suit the product. It writes the picks down and throws out any that match the common default or the last project it built. Section 5 of the skill then covers the code itself: comments, naming, how the CSS is organised, how much JavaScript, and what to do with a form that has no backend.

The bar is the crafted web of roughly 2005 to 2012: Panic, Basecamp, A List Apart, early Stripe, Apple product pages, textured app design. Where generated UI reaches for a gradient, this skill reaches for a printed object: a menu card, a ticket, a ledger, a legal document, an estate agent's particulars sheet.

Content is written for the place the product is in. That means the local currency, the way people there pay (M-Pesa rather than a generic checkout), and local formats, institutions and paperwork. The examples are set in Kenya, so they mention KSh, eTIMS, KRA, Ardhisasa, Nanyuki and Kisumu.

The skill also lists the tells of current models. The purple gradient and glass cards are on the list, but so is the quieter default that turned up in the baselines above. In a product that already has a look, it keeps that look and applies only the craft and code rules. Every example works down to 360px, keeps its signature component on a phone, and has visible focus styles and labelled inputs.

To check your own output, run `python3 scripts/tells.py page.html styles.css App.jsx`. It prints each tell with its line number.

## How it compares

The same four prompts with no skill, this skill, Anthropic's frontend-design, Together AI's Hallmark and ui-craft: [docs/COMPARISON.md](docs/COMPARISON.md). In short, this skill wrote no code comments and loaded no web fonts on any page, and put the most local detail into the Kenyan pages. frontend-design was close on variety. Hallmark was the most polished and the cleanest by its own lint, but three of its four pages shared one look. ui-craft was clean and modern but closest to the generic product look, with a raised middle pricing card and the most comments. `python3 scripts/compare.py` recomputes the numbers.

The rules live in [`skills/classic-handmade-ui/SKILL.md`](skills/classic-handmade-ui/SKILL.md). Every other format in this repo is generated from that file.

## Install

Quick commands below. For step-by-step instructions, how to check it's working and troubleshooting, see the **[full install guide](docs/INSTALL.md)**.

### Any agent the skills CLI supports

```
npx skills add classic-handmade/classic-handmade-ui
```

The [skills CLI](https://skills.sh) asks which agents to install it for.

### Claude Code (plugin)

```
/plugin marketplace add classic-handmade/classic-handmade-ui
/plugin install classic-handmade-ui@classic-handmade-ui
```

### Claude Code (plain skill)

```
git clone https://github.com/classic-handmade/classic-handmade-ui
cd classic-handmade-ui
./install.sh claude                 # all projects (~/.claude/skills)
./install.sh claude-project ~/myapp # one project
```

### Claude apps (claude.ai, desktop)

Download `classic-handmade-ui.skill` from the [latest release](https://github.com/classic-handmade/classic-handmade-ui/releases/latest) and upload it under Settings > Capabilities > Skills.

### Gemini CLI

```
gemini extensions install https://github.com/classic-handmade/classic-handmade-ui
```

or `./install.sh gemini`.

### Other agents

Run from the cloned repo, pointing at your project:

| Agent | Command | File it writes |
|---|---|---|
| Cursor | `./install.sh cursor ~/myapp` | `.cursor/rules/classic-handmade-ui.mdc` |
| Windsurf | `./install.sh windsurf ~/myapp` | `.windsurf/rules/classic-handmade-ui.md` |
| Cline | `./install.sh cline ~/myapp` | `.clinerules/classic-handmade-ui.md` |
| GitHub Copilot | `./install.sh copilot ~/myapp` | `.github/instructions/classic-handmade-ui.instructions.md` |
| Codex, Jules, Aider, Zed, Amp and other AGENTS.md readers | `./install.sh agents ~/myapp` | appends to `AGENTS.md` |
| All of the above at once | `./install.sh all ~/myapp` | |

Anything else: paste the body of `SKILL.md` into the agent's custom instructions.

## Check a page for tells

```text
$ python3 scripts/tells.py examples/saas-pricing/before.html
examples/saas-pricing/before.html:18: pill radius
examples/saas-pricing/before.html:19: pill radius
examples/saas-pricing/before.html:25: pill radius
examples/saas-pricing/before.html: no focus style
examples/saas-pricing/before.html: no media query
1 file(s), 5 problem(s)
```

It is a quick screen for the mechanical tells, not a judge of taste: a clean result means the obvious problems are gone, not that the page is good.

## Editing

Change `skills/classic-handmade-ui/SKILL.md`, then run `./build.sh` to regenerate the files in `dist/`, `GEMINI.md` and the `.skill` file. `python3 scripts/check-examples.py` checks every example and `python3 scripts/check-repo.py` checks the manifests, versions and links. CI runs these and more on every pull request; see [what must pass](CONTRIBUTING.md#9-wait-for-the-checks).

## Contributing

Pull requests and issues are welcome, especially reports of AI-looking output the skill still lets through. See [CONTRIBUTING.md](CONTRIBUTING.md) for a step-by-step guide. Install screenshots are a good first contribution: see [the list](docs/images/README.md).

## Changes

See [CHANGELOG.md](CHANGELOG.md). Security reports go through [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
