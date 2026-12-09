# Contributing to classic-handmade-ui

Thanks for helping. This project is a single set of rules, [`skills/classic-handmade-ui/SKILL.md`](skills/classic-handmade-ui/SKILL.md), that teaches AI agents to build UI that looks hand-made. A build script turns that file into formats for Claude, Cursor, Windsurf, Cline, Copilot, Gemini and AGENTS.md tools.

You don't need to be a designer or an expert to help. Most useful contributions start with "the agent still did this".

- [Ways to contribute](#ways-to-contribute)
- [Your first contribution, step by step](#your-first-contribution-step-by-step)
- [Project layout](#project-layout)
- [Writing good rules](#writing-good-rules)
- [Adding an example](#adding-an-example)
- [Adding support for another agent](#adding-support-for-another-agent)
- [Pull request checklist](#pull-request-checklist)
- [How reviews work](#how-reviews-work)
- [Releases (maintainers)](#releases-maintainers)
- [Conduct](#conduct)

---

## Ways to contribute

| You have... | Do this | Skill needed |
|---|---|---|
| Seen an agent produce AI-looking UI while using the skill | [Open an "AI tell" issue](https://github.com/ezekielkibiego/classic-handmade-ui/issues/new?template=ai-tell.md) with a screenshot | None |
| An idea for a better or clearer rule | Edit `SKILL.md` and open a pull request | Markdown |
| A before-and-after comparison | Add it to `examples/` | Basic HTML |
| Screenshots of the install steps | Add them to `docs/images/` (see [the list](docs/images/README.md)) | None |
| A tool that isn't supported | [Open a "support another agent" issue](https://github.com/ezekielkibiego/classic-handmade-ui/issues/new?template=new-agent.md), or add it yourself | Shell basics |
| Found a typo or confusing docs | Fix it in a pull request | None |
| Time to review | Comment on open pull requests and test them with your agent | None |

Issues labelled **good first issue** are a good place to start.

---

## Your first contribution, step by step

If you've never made a pull request before, follow these steps. You only need a GitHub account and Git.

### 1. Fork the repo

Click **Fork** at the top right of the repo page. This makes your own copy under your account.

### 2. Clone your fork

```sh
git clone https://github.com/<your-username>/classic-handmade-ui.git
cd classic-handmade-ui
```

### 3. Create a branch

Name it after what you're changing:

```sh
git checkout -b rule/no-hover-lift
```

Branch prefixes we use: `rule/` for rule changes, `example/` for examples, `format/` for new agents, `docs/` for documentation.

### 4. Make your change

Edit `skills/classic-handmade-ui/SKILL.md`, or add files in `examples/` or `docs/`.

**Never edit these by hand.** They're generated and your changes would be overwritten:

- anything in `dist/`
- `GEMINI.md`

### 5. Rebuild the generated files

```text
$ ./build.sh
built from skills/classic-handmade-ui/SKILL.md
```

On Windows, use Git Bash or WSL.

### 6. Test it with a real agent

Install your version into a test project and try it:

```sh
./install.sh claude-project ~/tmp/test-site    # or cursor, copilot, etc.
```

Give the agent the prompt from [`examples/bootcamp-landing/prompt.txt`](examples/bootcamp-landing/prompt.txt), or one related to your change. Check that the rule does what you intended and doesn't break anything else. Keep a screenshot for your pull request.

### 7. Commit and push

```sh
git add -A
git commit -m "Ban hover lift on cards and buttons"
git push -u origin rule/no-hover-lift
```

Write commit messages as a short plain sentence saying what the change does.

### 8. Open a pull request

GitHub shows a **Compare & pull request** button on your fork after you push. Click it, fill in the template and submit.

### 9. Wait for the checks

Five checks run on every pull request, and all five must pass before it can be merged:

| Check | What it tests | Run it yourself |
|---|---|---|
| Manifests, versions and links | The manifests parse and share one version, the changelog has that version, the skill's frontmatter is valid, and no relative link in a Markdown file is broken | `python3 scripts/check-repo.py` |
| Generated files match SKILL.md | You ran `./build.sh` after changing the skill, and the `.skill` file holds it | `./build.sh` then `git status` |
| Scripts lint and behave | `shellcheck` passes on the shell scripts, the Python compiles, and `tells.py` still tells a baseline from an example | `shellcheck install.sh build.sh` |
| Every install target works | `install.sh` puts each format in the right place, and keeps an existing `AGENTS.md` | `./install.sh all /tmp/app` |
| Examples are complete, clean and fit a phone | Every example has its files and passes `tells.py`, and no after page scrolls sideways at 360px or 390px in Chromium | `python3 scripts/check-examples.py` and `node scripts/check-overflow.mjs` |

If "Generated files" fails, run `./build.sh`, commit and push again. The overflow check needs Playwright: `npm install --no-save playwright && npx playwright install chromium`.

---

## Project layout

```text
classic-handmade-ui/
├── skills/classic-handmade-ui/SKILL.md   ← the source; edit this
├── .claude-plugin/
│   ├── plugin.json                       ← Claude Code plugin manifest
│   └── marketplace.json                  ← lets people add the repo as a marketplace
├── gemini-extension.json                 ← Gemini CLI extension manifest
├── GEMINI.md                             ← generated
├── dist/                                 ← generated, one folder per agent
│   ├── cursor/  windsurf/  cline/  copilot/  agents-md/
│   └── classic-handmade-ui.skill         ← built locally, not committed
├── examples/                             ← before-and-after comparisons
├── docs/
│   ├── INSTALL.md                        ← detailed install guide
│   └── images/                           ← screenshots for the guide
├── build.sh                              ← regenerates everything from SKILL.md
├── install.sh                            ← installs into a user's tools
└── .github/                              ← CI, issue and PR templates
```

---

## Writing good rules

Agents read the whole skill on every task, so each line has to earn its place.

**Be concrete.** Give numbers, names and values.

- ✅ `Border radius 0–4px.`
- ❌ `Keep corners subtle.`

**Pair every ban with an alternative.** An agent told only what not to do will guess, and guess badly.

- ✅ `No gradient buttons. Use a solid fill with a 1px border one shade darker.`
- ❌ `No gradient buttons.`

**Target real behaviour.** Add a rule because you've seen agents do the thing, and show it in your pull request. Don't add rules for problems that might happen.

**Keep the style.** Short lines, plain words and the existing section structure. Put a new ban in the banned list and its fix in the "use instead" list of the same section.

**Protect variety.** The skill exists because AI output all looks the same. Never add a rule that pushes every page toward one look, such as one required font, one layout or one palette. Rules should widen the range of good choices or remove a default, not set a new default.

**Aim for beautiful, not plain.** The goal is work a good designer would be proud of. Classic and hand-made doesn't mean dated, bare or minimal. If a rule would make pages duller, it's wrong.

**Mind the length.** If `SKILL.md` grows past roughly 200 lines, look for rules to merge or drop in the same pull request.

### Changes that need discussion first

Open an issue before starting work if you want to:

- change the overall direction, such as the era or reference sites
- remove a whole section
- add a new top-level section
- rename the skill

---

## Adding an example

Examples prove the skill works and help reviewers judge rule changes.

1. Create a folder in `examples/` named after what it shows, such as `examples/pricing-page`.
2. Add these files:

   | File | Contents |
   |---|---|
   | `prompt.txt` | The exact prompt you gave the agent |
   | `before.html` | The agent's first attempt **without** the skill, unedited |
   | `after.html` | Output **with** the skill installed |
   | `before.png`, `after.png` | Screenshots at 1280×800 |
   | `notes.md` | Agent, model and date for each page, the choices table and what the baseline did |

3. Use made-up names and content, not real businesses or people.
4. Choose a sphere or structure the gallery doesn't already have. Fill in the choices table in `notes.md` (copy one from an existing example).
5. Never edit `before.html`. If the baseline is better than you expected, that is a finding: say so in `notes.md`.
6. Keep the "after" output mostly as it came. Fixing small breakage is fine, but say so in `notes.md`. If you wrote or polished it by hand, say that too.
7. Check it at 1280px and 390px wide, then run `python3 scripts/check-examples.py`. The after page must pass `scripts/tells.py`: no tells, no comments, a viewport tag, a focus style and a media query.

To make the screenshots consistently, you can use Playwright:

```sh
pip install playwright && playwright install chromium
python3 - <<'EOF'
from playwright.sync_api import sync_playwright
import pathlib
d = pathlib.Path("examples/pricing-page").resolve()
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1280, "height": 800})
    for name in ("before", "after"):
        page.goto(f"file://{d}/{name}.html")
        page.screenshot(path=str(d / f"{name}.png"))
EOF
```

---

## Adding support for another agent

1. Find out where the tool reads rule or instruction files from, and in what format (any frontmatter fields, file extension). Link the official docs in your pull request.
2. In `build.sh`, add a block that writes the file into `dist/<tool>/`, keeping the same folder path the tool expects. Copy an existing block, such as Cursor's, as a starting point.
3. In `install.sh`, add a target that copies it into the user's project or home folder. Add it to the `all` list if it's project-level. Add it to the usage line.
4. Add the tool to the table in `README.md` and a section in `docs/INSTALL.md`, including how to confirm it loaded.
5. Run `./build.sh` and test the install in a real project.

---

## Pull request checklist

Before you submit:

- [ ] I edited `SKILL.md` and didn't hand-edit `dist/` or `GEMINI.md`
- [ ] I ran `./build.sh` and committed the result
- [ ] `python3 scripts/check-repo.py` and `python3 scripts/check-examples.py` pass
- [ ] I tested the change with at least one real agent
- [ ] Rule changes include a screenshot or snippet showing the problem, and ideally the result after
- [ ] Docs are updated if I changed install steps or added a tool
- [ ] The pull request does one thing. Separate changes go in separate pull requests.

---

## How reviews work

- A maintainer aims to respond within a week. If you've heard nothing after that, a polite comment on the pull request is welcome.
- Reviewers may test your change with their own agents and post results.
- Expect questions and requests for changes. That's normal and not a rejection.
- Rule changes are judged on evidence: does the output look more hand-made with the change than without it?
- Once approved and checks pass, a maintainer merges with **Squash and merge**.

---

## Releases (maintainers)

`main` is protected: every change, a release included, goes through a pull request that passes the check.

1. Add a section for the new version to the top of [CHANGELOG.md](CHANGELOG.md), with a link for it at the bottom. Use [semantic versioning](https://semver.org): patch for wording fixes, minor for new rules, examples or tools, major for a change in how the skill is installed or named.
2. Bump `version` in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `gemini-extension.json`.
3. Open a pull request titled `Release vX.Y.Z` and squash-merge it.
4. Tag the merged commit and push the tag:

   ```sh
   git switch main && git pull
   git tag -a v1.1.0 -m "classic-handmade-ui 1.1.0"
   git push origin v1.1.0
   ```

5. The release workflow builds `classic-handmade-ui.skill`, attaches it to a GitHub release, and uses the changelog section as the notes. It fails if that section is missing.

---

## Conduct

Be kind, assume good faith and keep feedback about the work, not the person. Harassment, insults and personal attacks aren't welcome. Maintainers may edit or remove comments, close issues or block accounts that don't follow this. To report a problem privately, contact a maintainer through their GitHub profile. Security problems go through [SECURITY.md](SECURITY.md).

By contributing, you agree your contribution is released under the project's [MIT License](LICENSE).
