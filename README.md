# classic-handmade-ui

A skill for AI coding agents that does two things most design skills don't:

1. **It makes every project different.** Other anti-slop rules stop sameness within one page. This one also stops the agent reusing a structure, theme or typeface from one product to the next, so a bakery, a law firm and a radio app come out as three different designs.
2. **It makes the code look human-written.** No comment over every block, no utility soup, no wrapper divs or habitual ARIA, no token system bigger than the page. Plain CSS grouped by page area, short class names, semantic HTML.

![Without the skill: eighteen products, one quiet template](examples/gallery-before.png)

![With the skill: eighteen products, eighteen designs](examples/gallery-after.png)

The top image is real. Each page is the unedited first attempt of Claude Sonnet 5.5 with no skill loaded, given a one-line prompt. They are competent pages, and most of them are the same page: `system-ui` text, a Georgia headline on a dark band over cream, one small button, then rows of equal bordered boxes. The bottom image shows the same prompts with the skill applied. How each pair was made is written down in [examples/](examples/).

## What it does differently

- **Variety across projects, not just within a page.** The agent picks a page structure, navigation, theme, type pairing and a signature component from the product, writes the picks down, and rejects any pick that matches the common default or the last project it built.
- **Code a reviewer would take for a person's.** Section 5 of the skill covers comments, naming, CSS organisation, JavaScript size and how to handle a form with no backend.
- **The classic hand-built web as the bar.** The reference is the crafted web of around 2005 to 2012: Panic, Basecamp, A List Apart, early Stripe, Apple product pages, textured app design. Printed-object metaphors (a menu card, a ticket, a ledger, a legal document, a particulars sheet) do the work that gradients do in generated UI.
- **Content for the place the product is in.** Prices in the local currency, the way people there actually pay (M-Pesa, not "checkout"), local formats, institutions and paperwork. The examples are set in Kenya: KSh, eTIMS, KRA, Ardhisasa, Nanyuki and Kisumu.
- **Today's AI tells, not 2023's.** Besides the purple gradient and glass cards, the skill names the quieter default current models fall into, found by running the baselines above.
- **Small screens and accessibility as part of the craft.** Every example works from 360px, keeps its signature component on a phone, and has visible focus styles and labelled inputs.
- **A checker you can run on your own output.** `python3 scripts/tells.py page.html styles.css App.jsx` lists every tell with its line number.

## How it compares

The same four prompts with no skill, this skill, Anthropic's frontend-design and Together AI's Hallmark: [docs/COMPARISON.md](docs/COMPARISON.md). In short, this skill wrote no code comments and loaded no web fonts on any page, and put the most local detail into the Kenyan pages. frontend-design was close on variety. Hallmark was the most polished and the cleanest by its own lint, but three of its four pages shared one look. The comparison also found that this skill leans on cream paper themes and let one page overflow on a phone; both now have rules.

The rules live in [`skills/classic-handmade-ui/SKILL.md`](skills/classic-handmade-ui/SKILL.md). Every other format in this repo is generated from that file.

## Install

Quick commands below. For step-by-step instructions, how to check it's working and troubleshooting, see the **[full install guide](docs/INSTALL.md)**.

### Claude Code (plugin)

```
/plugin marketplace add ezekielkibiego/classic-handmade-ui
/plugin install classic-handmade-ui@classic-handmade-ui
```

### Claude Code (plain skill)

```
git clone https://github.com/ezekielkibiego/classic-handmade-ui
cd classic-handmade-ui
./install.sh claude                 # all projects (~/.claude/skills)
./install.sh claude-project ~/myapp # one project
```

### Claude apps (claude.ai, desktop)

Download `classic-handmade-ui.skill` from the [latest release](https://github.com/ezekielkibiego/classic-handmade-ui/releases/latest) and upload it under Settings > Capabilities > Skills.

### Gemini CLI

```
gemini extensions install https://github.com/ezekielkibiego/classic-handmade-ui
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

Change `skills/classic-handmade-ui/SKILL.md`, then run `./build.sh` to regenerate the files in `dist/`, `GEMINI.md` and the `.skill` file. `python3 scripts/check-examples.py` checks every example; CI runs both.

## Contributing

Pull requests and issues are welcome, especially reports of AI-looking output the skill still lets through. See [CONTRIBUTING.md](CONTRIBUTING.md) for a step-by-step guide. Install screenshots are a good first contribution: see [the list](docs/images/README.md).

## License

[MIT](LICENSE)
