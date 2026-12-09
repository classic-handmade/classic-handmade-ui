# Changelog

All notable changes to the skill are listed here. Versions follow [semantic versioning](https://semver.org/): a new rule or example is a minor release, a wording fix is a patch, and a change to how the skill is installed or named is a major one.

## [1.1.0] - 2026-12-09

### Skill

- Existing products: in a product that already has a look, the variety rules are off. The agent keeps the product's palette, type and components, and applies the craft, accessibility and code rules inside them.
- States: loading, empty and error screens, long and odd data, and filters for long tables.
- Frameworks and component libraries: change Tailwind, shadcn/ui or MUI defaults once in the theme, keep utility strings in components, and build the signature component by hand.
- A new process step: when the agent can open a browser or take a screenshot, it looks at the page at desktop width and at 360px and fixes what it sees.

## [1.0.0] - 2026-12-09

First release.

### Skill

- Picks a page structure, navigation, theme, type pairing and signature component for each product, and rejects picks that match the common AI default or the previous project.
- Rules for human-looking code: comments, naming, CSS organisation, JavaScript size, forms with no backend.
- Names the quieter default current models fall into (`system-ui` text, a Georgia headline on a dark band over cream, equal bordered boxes), found by running real baselines.
- Local content: currency, payment methods, formats and institutions for the place the product is in.
- Rules for data, small screens down to 360px, and accessibility.
- Keeps paper themes to every other project, so the skill doesn't become its own template.

### Formats

- Claude Code plugin and marketplace, plain Claude Code skill, `.skill` file for the Claude apps.
- Gemini CLI extension, Cursor, Windsurf, Cline, GitHub Copilot, and `AGENTS.md` for Codex, Jules, Aider, Zed and Amp.
- `install.sh` for every format, generated from one `SKILL.md` by `build.sh`.

### Examples and tools

- Eighteen before-and-after examples. Each before is an unedited baseline run with no skill loaded.
- A comparison with Anthropic's frontend-design and Together AI's Hallmark on four prompts, in [docs/COMPARISON.md](docs/COMPARISON.md).
- `scripts/tells.py` lists AI tells in HTML, CSS and JSX by line; `scripts/check-examples.py` checks every example in CI.

[1.1.0]: https://github.com/ezekielkibiego/classic-handmade-ui/releases/tag/v1.1.0
[1.0.0]: https://github.com/ezekielkibiego/classic-handmade-ui/releases/tag/v1.0.0
