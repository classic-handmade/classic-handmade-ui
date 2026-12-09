# Examples

Eighteen products from different fields, each built twice from the same one-line prompt.

![Without the skill](gallery-before.png)

![With the skill](gallery-after.png)

Both rows are real. Each page is the first attempt of Claude Sonnet 5.5, running as a Claude Code subagent in a fresh context, given only `prompt.txt` (9 December 2026). **Before** had no skill loaded. **After** was told to read and follow [SKILL.md](../skills/classic-handmade-ui/SKILL.md) v1.1.0. Three afters needed a small fix to pass the checks, and each fix is described in that example's `notes.md`.

The baselines are not bad pages, and they are not the purple template of older models. They share a quieter default: `system-ui` text, a Georgia headline on a dark band over a cream page, one small button, then sections of equal boxes. The conference, hotel, law firm, appeal and restaurant baselines are the same layout with different words.

The afters are more varied and much more specific, but they have habits of their own, and the next version of the skill addresses them:

- 8 of 18 used a split screen with a fixed coloured panel, usually holding a numbered contents list.
- 9 of 18 paired Rockwell headings with Gill Sans text. Rockwell comes with Microsoft Office, not with Windows, and the agents' font stacks fall back to Courier New, so on a plain Windows machine those headings render in a typewriter face. The screenshots show that fallback.
- 2 of 18 wrote CSS comments labelling sections, which the skill forbids, and one shipped a script error.
- None of the 18 looked at its page in a browser, although step 8 asks for it when possible.

None used a cream paper theme as its main look, which the previous version's rule set out to stop.

| Example | Field | Structure | Type | Theme | After |
|---|---|---|---|---|---|
| [Coding bootcamp](bootcamp-landing/) | Education | Timeline: a 12-week timetable | Grotesque, monospace labels | Cool neutrals on a faint grid, signal orange | ![](bootcamp-landing/after.png) |
| [Roman trattoria](restaurant/) | Hospitality | Split screen | Condensed poster face, Gill Sans | Tomato red and butter yellow on plaster | ![](restaurant/after.png) |
| [Coffee roaster product page](shop-product/) | E-commerce | Split screen: the bag on a red panel | Condensed poster face, Gill Sans | Cherry red, kraft, ink | ![](shop-product/after.png) |
| [Invoicing app pricing](saas-pricing/) | SaaS | Table-first: plans as rate-card rows | Grotesque, monospace figures | Grey-blue ruled paper, signal orange | ![](saas-pricing/after.png) |
| [Logistics operations dashboard](admin-dashboard/) | Internal tools | Table-first: the case list is the page | Rockwell, Gill Sans, monospace | Concrete grey, steel navy, hazard amber | ![](admin-dashboard/after.png) |
| [Long-form dispatch](blog-article/) | Publishing | Editorial column with margin notes | Rockwell, Gill Sans | Red-soil brown, maize yellow | ![](blog-article/after.png) |
| [Rate-limiting API reference](api-docs/) | Developer tools | Docs: nav tree, content, code column | Franklin Gothic, monospace | Slate and navy, hazard amber | ![](api-docs/after.png) |
| [Architecture studio](portfolio/) | Creative / personal | Split screen: a drawing-sheet index | Condensed grotesque, monospace | Concrete neutrals, laterite red | ![](portfolio/after.png) |
| [Family clinic appointment](clinic-booking/) | Healthcare | Form-first, with a week diary per doctor | Rockwell, Gill Sans | Clinical neutrals, deep pine, amber | ![](clinic-booking/after.png) |
| [JavaScript conference](conference/) | Events | Timeline: a ferry-style departure board | Condensed poster face, Trebuchet | Lake blue, sun yellow, coral | ![](conference/after.png) |
| [Community library appeal](nonprofit-appeal/) | Nonprofit | Split screen: a letter beside a bookshelf tracker | Condensed poster face, humanist sans | Cobalt, sun yellow, clay red | ![](nonprofit-appeal/after.png) |
| [Country guest house](hotel/) | Travel | Split screen: a board of nine pigeonholes | Rockwell, Gill Sans | Oxblood and brass on limewash | ![](hotel/after.png) |
| [Mac app product page](mac-app/) | Software | Split screen: a pantry shelf | Rockwell, Gill Sans | Tomato red and butter yellow on enamel white | ![](mac-app/after.png) |
| [Radio app screen](mobile-app/) | Mobile app | Single task: a draggable FM dial | Condensed poster face, humanist sans | Sun yellow, ink, brick red | ![](mobile-app/after.png) |
| [Bakery sales dashboard](sales-dashboard/) | Retail analytics | Magazine grid with file tabs per branch | Rockwell, Gill Sans | Oven brown, crust amber, chalkboard green | ![](sales-dashboard/after.png) |
| [Railway component sheet](components/) | Design system | Specification sheet around a departures board | Rockwell, Gill Sans, monospace | Laterite red and signal yellow on grey | ![](components/after.png) |
| [Law firm](law-firm/) | Legal | Split screen: a fee board | Rockwell, Gill Sans | Bottle green and ochre on grey-white | ![](law-firm/after.png) |
| [Property particulars](real-estate/) | Real estate | Split screen: an interactive floor plan | Rockwell, Gill Sans | Laterite red, moss green, stone | ![](real-estate/after.png) |

Each folder has `prompt.txt`, `before.html`, `after.html`, screenshots and `notes.md`, which records the choices the agent reported on each axis from section 2 of the skill. `reference.html` is an earlier page written by hand to show what the skill aims for; it is not agent output.

## Adding an example

See [CONTRIBUTING.md](../CONTRIBUTING.md#adding-an-example). New examples are most useful when they cover a sphere or a structure that isn't here yet: government services, a school portal, a music artist, a farm co-op, a news front page, a hospital ward rota.
