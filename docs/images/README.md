# Screenshots for the install guide

`docs/INSTALL.md` has a 📷 slot for each screenshot below. They have to be captured from real apps, so they start empty. This is a good first contribution.

## How to capture

- Use a clean account or project with no unrelated personal information, other repos or chat history visible.
- Crop to the part that matters. Include enough around it that people can find it in their own app.
- Light theme, normal zoom (100%) and an English interface.
- PNG, at most 1400px wide and under 300 KB. Run it through a compressor such as [TinyPNG](https://tinypng.com) or `pngquant`.
- Blur or remove email addresses, names and avatars, unless they're your own and you're happy to show them.
- Use the exact file name listed. That's what the guide links to.

## Wanted

| File | What it should show |
|---|---|
| `claude-code-marketplace-add.png` | Claude Code terminal after `/plugin marketplace add classic-handmade/classic-handmade-ui`, with the confirmation line |
| `claude-code-plugin-install.png` | The `/plugin` menu with `classic-handmade-ui` selected and its description visible |
| `github-release-assets.png` | The GitHub release page with **Assets** expanded and `classic-handmade-ui.skill` visible |
| `claude-settings-skills.png` | Claude settings with the Skills section visible |
| `claude-skill-upload.png` | The skill upload dialog with the `.skill` file selected |
| `claude-skill-enabled.png` | The skills list with `classic-handmade-ui` switched on |
| `cursor-rules.png` | Cursor Settings → Rules, with `classic-handmade-ui` under project rules |
| `windsurf-rules.png` | Windsurf Customizations panel with the rule under workspace rules |
| `cline-rules.png` | The Cline rules popover with the rule switched on |
| `copilot-references.png` | A Copilot Chat reply with References expanded, showing the instructions file |

## Adding one

1. Save the image here using the file name from the table.
2. In `docs/INSTALL.md`, replace the matching `> 📷 Screenshot slot` block with an image link, for example:

   ```markdown
   ![Cursor rules settings showing classic-handmade-ui](images/cursor-rules.png)
   ```

   Write alt text that describes what's in the picture.
3. Open a pull request. Mention which app and version you captured it from.

If an app's interface changes and a screenshot goes out of date, a pull request replacing it is very welcome.
