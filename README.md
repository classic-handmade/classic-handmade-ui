# classic-handmade-ui

A skill for AI coding agents. It makes them build UI that looks designed by a skilled person for this specific product, with variety, character and craft, and write frontend code that reads like a person wrote it.

![Without the skill: twelve products, one template](examples/gallery-before.png)

![With the skill: twelve products, twelve designs](examples/gallery-after.png)

AI agents give every product the same page: dark purple gradient, centered hero, three glass cards, emoji, filler copy. This skill makes them choose a structure, theme, type and signature detail that belong to the product, and build it with real craft. See the [twelve examples](examples/).

The rules live in [`skills/classic-handmade-ui/SKILL.md`](skills/classic-handmade-ui/SKILL.md). Every other format in this repo is generated from that file.

## Install

Quick commands below. For step-by-step instructions, how to check it's working and troubleshooting, see the **[full install guide](docs/INSTALL.md)**.

Replace `YOUR-USERNAME` with the GitHub account that hosts this repo.

### Claude Code (plugin)

```
/plugin marketplace add YOUR-USERNAME/classic-handmade-ui
/plugin install classic-handmade-ui@classic-handmade-ui
```

### Claude Code (plain skill)

```
git clone https://github.com/YOUR-USERNAME/classic-handmade-ui
cd classic-handmade-ui
./install.sh claude                 # all projects (~/.claude/skills)
./install.sh claude-project ~/myapp # one project
```

### Claude apps (claude.ai, desktop)

Download `classic-handmade-ui.skill` from the [latest release](https://github.com/YOUR-USERNAME/classic-handmade-ui/releases/latest) and upload it under Settings > Capabilities > Skills.

### Gemini CLI

```
gemini extensions install https://github.com/YOUR-USERNAME/classic-handmade-ui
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

## Editing

Change `skills/classic-handmade-ui/SKILL.md`, then run `./build.sh` to regenerate the files in `dist/`, `GEMINI.md` and the `.skill` file.


## Contributing

Pull requests and issues are welcome, especially reports of AI-looking output the skill still lets through. See [CONTRIBUTING.md](CONTRIBUTING.md) for a step-by-step guide. Install screenshots are a good first contribution: see [the list](docs/images/README.md).

## License

MIT
