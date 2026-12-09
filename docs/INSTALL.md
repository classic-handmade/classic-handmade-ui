# Installing classic-handmade-ui

This guide walks through installing the skill in each supported AI tool, step by step, with the output you should see and how to check it's working.

- [Before you start](#before-you-start)
- [Claude Code (plugin)](#claude-code-plugin)
- [Claude Code (plain skill)](#claude-code-plain-skill)
- [Claude apps: claude.ai, desktop and mobile](#claude-apps)
- [Gemini CLI](#gemini-cli)
- [Cursor](#cursor)
- [Windsurf](#windsurf)
- [Cline](#cline)
- [GitHub Copilot](#github-copilot)
- [Codex, Aider, Zed, Jules, Amp and other AGENTS.md tools](#agentsmd-tools)
- [The skills CLI](#the-skills-cli)
- [Any other tool](#any-other-tool)
- [Check that it works](#check-that-it-works)
- [Updating and uninstalling](#updating-and-uninstalling)
- [Troubleshooting](#troubleshooting)

---

## Before you start

Most methods need a copy of the repo:

```sh
git clone https://github.com/classic-handmade/classic-handmade-ui.git
cd classic-handmade-ui
```

`install.sh` works on macOS, Linux and Windows (inside Git Bash or WSL). Every command takes a target and, for project-level installs, the path to your project:

```sh
./install.sh <target> [project-dir]
```

Running it with no target prints the list of targets:

```text
$ ./install.sh
usage: ./install.sh {claude|claude-project|cursor|windsurf|cline|copilot|agents|gemini|all} [project-dir]
```

**User-level vs project-level.** A user-level install applies to every project you open. A project-level install writes a file into one project, which you can commit so your whole team gets it.

| Target | Level | Where the file goes |
|---|---|---|
| `claude` | User | `~/.claude/skills/classic-handmade-ui/SKILL.md` |
| `claude-project` | Project | `<project>/.claude/skills/classic-handmade-ui/SKILL.md` |
| `gemini` | User | `~/.gemini/extensions/classic-handmade-ui/` |
| `cursor` | Project | `<project>/.cursor/rules/classic-handmade-ui.mdc` |
| `windsurf` | Project | `<project>/.windsurf/rules/classic-handmade-ui.md` |
| `cline` | Project | `<project>/.clinerules/classic-handmade-ui.md` |
| `copilot` | Project | `<project>/.github/instructions/classic-handmade-ui.instructions.md` |
| `agents` | Project | appended to `<project>/AGENTS.md` |
| `all` | Project | every project-level file above |

---

## Claude Code (plugin)

This is the recommended route for Claude Code. Plugins update with one command and can be switched on and off.

**1. Add the marketplace.** In a Claude Code session, run:

```text
/plugin marketplace add classic-handmade/classic-handmade-ui
```

Claude Code reads `.claude-plugin/marketplace.json` from the repo and confirms the marketplace was added.

> 📷 **Screenshot slot:** `docs/images/claude-code-marketplace-add.png`
> Claude Code terminal after the command, showing the confirmation line.

**2. Install the plugin.**

```text
/plugin install classic-handmade-ui@classic-handmade-ui
```

The first name is the plugin and the part after `@` is the marketplace. Both are `classic-handmade-ui`.

You can also run `/plugin` on its own, open **Browse plugins**, pick `classic-handmade-ui` and choose **Install**.

> 📷 **Screenshot slot:** `docs/images/claude-code-plugin-install.png`
> The `/plugin` menu with `classic-handmade-ui` selected and its description visible.

**3. Restart Claude Code** if it asks you to, so the skill loads.

**4. Confirm.** Run `/plugin` and check that `classic-handmade-ui` is listed as installed and enabled.

**For teams:** add the marketplace to your project's `.claude/settings.json` so everyone who opens the project is offered the plugin:

```json
{
  "extraKnownMarketplaces": {
    "classic-handmade-ui": {
      "source": { "source": "github", "repo": "classic-handmade/classic-handmade-ui" }
    }
  },
  "enabledPlugins": {
    "classic-handmade-ui@classic-handmade-ui": true
  }
}
```

---

## Claude Code (plain skill)

Use this if you don't want the plugin system.

For every project on your machine:

```text
$ ./install.sh claude
installed classic-handmade-ui for claude
```

For one project only (commit the result to share it with your team):

```text
$ ./install.sh claude-project ~/code/myapp
installed classic-handmade-ui for claude-project
```

Claude Code finds skills in these folders automatically. Start a new session to pick it up.

---

## Claude apps

For claude.ai on the web, the Claude desktop app and the Claude mobile app. Skills are uploaded once and then work across your apps.

**1. Download the skill file.** Open the repo's [latest release](https://github.com/classic-handmade/classic-handmade-ui/releases/latest) and download `classic-handmade-ui.skill` from **Assets**.

> 📷 **Screenshot slot:** `docs/images/github-release-assets.png`
> The GitHub release page with the **Assets** section open and `classic-handmade-ui.skill` highlighted.

**2. Open skill settings.** In Claude, go to **Settings → Capabilities** and find the **Skills** section. Code execution must be turned on for skills to work.

> 📷 **Screenshot slot:** `docs/images/claude-settings-skills.png`
> Claude settings with the Skills section visible.

**3. Upload.** Choose to upload a skill and select the `.skill` file you downloaded.

> 📷 **Screenshot slot:** `docs/images/claude-skill-upload.png`
> The upload dialog with the file selected.

**4. Make sure it's switched on.** `classic-handmade-ui` should appear in your skills list with its toggle on.

> 📷 **Screenshot slot:** `docs/images/claude-skill-enabled.png`
> The skills list showing `classic-handmade-ui` enabled.

On Team and Enterprise plans, an organisation owner may need to allow skills first, and can also add the skill for the whole organisation.

Settings menus change from time to time. If the steps above don't match what you see, search the [Claude Help Center](https://support.claude.com) for "skills".

---

## Gemini CLI

Install straight from GitHub:

```sh
gemini extensions install https://github.com/classic-handmade/classic-handmade-ui
```

Or from your clone:

```text
$ ./install.sh gemini
installed classic-handmade-ui for gemini
```

Either way, Gemini CLI loads `GEMINI.md` as context. Restart Gemini CLI, then run `/extensions list` to check that `classic-handmade-ui` is listed.

---

## Cursor

```text
$ ./install.sh cursor ~/code/myapp
installed classic-handmade-ui for cursor
```

This writes `.cursor/rules/classic-handmade-ui.mdc`. The rule has a description and is attached automatically when you work on `html`, `css`, `scss`, `js`, `jsx`, `ts`, `tsx`, `vue` or `svelte` files.

**Confirm:** open **Cursor Settings → Rules** and check that `classic-handmade-ui` is in the project rules list.

> 📷 **Screenshot slot:** `docs/images/cursor-rules.png`
> Cursor's Rules settings with `classic-handmade-ui` listed under project rules.

To apply it to every file, open the `.mdc` file and change `alwaysApply: false` to `alwaysApply: true`.

---

## Windsurf

```text
$ ./install.sh windsurf ~/code/myapp
installed classic-handmade-ui for windsurf
```

This writes `.windsurf/rules/classic-handmade-ui.md` with `trigger: model_decision`, so Cascade applies it when the task involves UI work.

**Confirm:** open the **Customizations** panel and check the rule under the workspace rules.

> 📷 **Screenshot slot:** `docs/images/windsurf-rules.png`

---

## Cline

```text
$ ./install.sh cline ~/code/myapp
installed classic-handmade-ui for cline
```

This writes `.clinerules/classic-handmade-ui.md`. Cline reads every file in `.clinerules/` for the workspace.

**Confirm:** in the Cline panel, open the rules popover under the chat box and check that the rule is listed and switched on.

> 📷 **Screenshot slot:** `docs/images/cline-rules.png`

---

## GitHub Copilot

```text
$ ./install.sh copilot ~/code/myapp
installed classic-handmade-ui for copilot
```

This writes `.github/instructions/classic-handmade-ui.instructions.md`. Its `applyTo` pattern attaches it to frontend files. Path-specific instruction files work in VS Code Copilot Chat and the Copilot coding agent.

**Confirm:** ask Copilot Chat a UI question in one of those files, then expand **References** on the reply. The instructions file should be listed.

> 📷 **Screenshot slot:** `docs/images/copilot-references.png`
> A Copilot Chat reply with References expanded, showing the instructions file.

---

## AGENTS.md tools

For OpenAI Codex, Aider, Zed, Google Jules, Amp, and other tools that read `AGENTS.md`:

```text
$ ./install.sh agents ~/code/myapp
installed classic-handmade-ui for agents
```

This **appends** the rules to `AGENTS.md` in your project and creates the file if there isn't one. Your existing content is kept. Running it twice adds the rules twice, so run it once.

For Aider, also add the file to its read list in `.aider.conf.yml`:

```yaml
read: AGENTS.md
```

---

## The skills CLI

The [skills CLI](https://skills.sh) installs agent skills from a GitHub repository for many agents at once. It needs Node.js.

1. Check that it can see the skill:

   ```sh
   npx skills add classic-handmade/classic-handmade-ui --list
   ```

   You should see one skill, `classic-handmade-ui`, with its description.

2. Install it:

   ```sh
   npx skills add classic-handmade/classic-handmade-ui
   ```

   It asks which of your agents to install it for.

3. Check that it works with the steps in [Check that it works](#check-that-it-works).

---

## Any other tool

Copy everything in `skills/classic-handmade-ui/SKILL.md` below the second `---` line and paste it into the tool's custom instructions, system prompt or rules setting.

---

## Check that it works

Give your agent this prompt:

```text
Build a landing page for a coding bootcamp called Riverside Code School. It offers three courses (Web Development, Data Science, Cloud Engineering), has an upcoming intake, and needs a way to apply.
```

Compare the result with [`examples/bootcamp-landing`](../examples/bootcamp-landing):

| Without the skill | With the skill |
|---|---|
| ![Before](../examples/bootcamp-landing/before.png) | ![After](../examples/bootcamp-landing/after.png) |

**Working:** a page that could only belong to this school, with its own structure, palette and type, at least one detail designed for it, specific copy and plain CSS. Try a second prompt for a different kind of product: it should come out looking completely different.

For seventeen more products, see the [examples gallery](../examples/).

**Not loaded:** a dark band across the top with a big serif headline and one small button, then rows of equal bordered boxes. Older models add a purple gradient, a "✨" badge and glass cards. If you see these, go to [Troubleshooting](#troubleshooting).

You can also screen the output with `python3 scripts/tells.py path/to/page.html` from the repo.

Some tools let you confirm directly. In Claude, you can ask "which skills did you use?", and Claude Code shows the skill in its tool activity.

---

## Updating and uninstalling

| Method | Update | Uninstall |
|---|---|---|
| Claude Code plugin | `/plugin marketplace update classic-handmade-ui` | `/plugin uninstall classic-handmade-ui@classic-handmade-ui` |
| Claude apps | Upload the new `.skill` file | Remove it from **Settings → Capabilities → Skills** |
| Gemini CLI | `gemini extensions update classic-handmade-ui` | `gemini extensions uninstall classic-handmade-ui` |
| `install.sh` targets | `git pull`, then run the same `install.sh` command again | Delete the file from the table in [Before you start](#before-you-start) |
| `agents` | Remove the old block from `AGENTS.md`, then run `./install.sh agents` again | Remove the block from `AGENTS.md` |

---

## Troubleshooting

**The agent ignores the rules.**
Start a new session or chat, because most tools only load rules at the start. Check the file is in the location from the table above. In Cursor or Copilot, make sure the file you're editing matches the glob pattern, or turn on `alwaysApply`.

**`./install.sh: Permission denied`**
Run `chmod +x install.sh build.sh` and try again.

**Windows: `./install.sh` isn't recognised**
Run it from Git Bash or WSL rather than PowerShell or Command Prompt.

**Claude app upload fails**
Make sure you uploaded the `.skill` file itself (a zip), not the repo zip. Check that code execution is turned on.

**Plugin install says the marketplace isn't found**
Check the repo is public and the name matches exactly: `classic-handmade/classic-handmade-ui`.

**Something else**
[Open an issue](https://github.com/classic-handmade/classic-handmade-ui/issues/new) with your tool and version, the command you ran and what you saw.
