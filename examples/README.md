# Examples

Eighteen products from different spheres, each built twice from the same one-line prompt.

![Without the skill](gallery-before.png)

![With the skill](gallery-after.png)

**Before** is the unedited first attempt of Claude Sonnet 5.5, running as a Claude Code subagent with no skill loaded, given only `prompt.txt` (9 December 2026). **After** was written to show the skill applied and checked in a browser at 1280px and 390px wide; it is not single-shot agent output. Pull requests that add real runs with the skill loaded are welcome.

The baselines are not bad pages, and they are not the purple template of older models. They share a quieter default: `system-ui` text, a Georgia headline on a dark band over a cream page, one small button, then sections of equal boxes. The conference, hotel, law firm, appeal and restaurant baselines are the same layout with different words. The afters each take a structure, theme, typeface and signature component from the product.

| Example | Sphere | Structure | Theme | After |
|---|---|---|---|---|
| [Coding bootcamp](bootcamp-landing/) | Education | Table-first, led by a big typeset numeral | Paper and ink: deep green, mustard, cream | ![](bootcamp-landing/after.png) |
| [Roman trattoria](restaurant/) | Hospitality | Printed object: the page is the menu card | Earthy: terracotta, olive, cream | ![](restaurant/after.png) |
| [Coffee roaster product page](shop-product/) | E-commerce | Split screen: product on a shelf, details beside it | Kraft brown, black, signal orange | ![](shop-product/after.png) |
| [Invoicing app pricing](saas-pricing/) | SaaS | Directory/table-first comparison | Paper and ink on ruled ledger paper | ![](saas-pricing/after.png) |
| [Logistics operations dashboard](admin-dashboard/) | Internal tools | Sidebar app with a dense work area | Cool technical neutrals: slate and amber | ![](admin-dashboard/after.png) |
| [Long-form dispatch](blog-article/) | Publishing | Editorial single column | Newsprint: black, white, oxblood | ![](blog-article/after.png) |
| [Rate-limiting API reference](api-docs/) | Developer tools | Docs: nav tree, content, code column | Cool neutrals with teal and amber, dark code panel | ![](api-docs/after.png) |
| [Architecture studio](portfolio/) | Creative / personal | Gallery with a numbered project index | High-contrast dark with brass | ![](portfolio/after.png) |
| [Family clinic appointment](clinic-booking/) | Healthcare | Form-first, with a summary beside it | Soft sage and white | ![](clinic-booking/after.png) |
| [JavaScript conference](conference/) | Events | Poster split plus a timetable | Saturated poster colour: red, blue, cream, black | ![](conference/after.png) |
| [Community library appeal](nonprofit-appeal/) | Nonprofit | Long letter, signed at the end | Paper letter with airmail stripe | ![](nonprofit-appeal/after.png) |
| [Country guest house](hotel/) | Travel | Full-bleed photo with one action panel | Dawn colours, slate and copper | ![](hotel/after.png) |
| [Mac app product page](mac-app/) | Software | Gallery: the app window leads, in the style of 2009 Mac product pages | Aluminium neutrals with one blue | ![](mac-app/after.png) |
| [Radio app screen](mobile-app/) | Mobile app | Printed object: the screen is a radio, in the textured style of 2011 | Linen, leather, cream dial, signal red | ![](mobile-app/after.png) |
| [Bakery sales dashboard](sales-dashboard/) | Retail analytics | Magazine grid of mixed blocks with file tabs | Chocolate, crust orange, flour white | ![](sales-dashboard/after.png) |
| [Railway component sheet](components/) | Design system | Numbered specification sheet: nav, buttons, form, cards, table, notices, footer | Railway enamel: green, cream, signal red | ![](components/after.png) |
| [Law firm](law-firm/) | Legal | Printed object: numbered clauses with margin notes | Ink navy on bond paper, red seal | ![](law-firm/after.png) |
| [Property particulars](real-estate/) | Real estate | Printed object: an agent's particulars sheet with a CSS floor plan | Dusty blue and brick on ivory | ![](real-estate/after.png) |

Each folder has `prompt.txt`, `before.html`, `after.html`, screenshots and `notes.md`, which records the choices made on each axis from section 2 of the skill.

## Adding an example

See [CONTRIBUTING.md](../CONTRIBUTING.md#adding-an-example). New examples are most useful when they cover a sphere or a structure that isn't here yet: government services, a school portal, a music artist, a farm co-op, a news front page, a hospital ward rota.
