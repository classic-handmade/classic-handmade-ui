---
name: classic-handmade-ui
description: Use when building any web UI, page, component or frontend code that should look crafted and hand-built by a skilled human designer-developer rather than AI-generated.
---

# Classic Hand-Made UI

Goal: interfaces that look like a talented designer-developer made them by hand, for this specific product, and code that reads like a person wrote it.

This is not about making things plain, dated or minimal. The best hand-built sites of the classic web (Panic, Basecamp, A List Apart, Mailchimp, Stripe's early site, Daring Fireball, Smashing Magazine, Apple around 2010, good restaurant and studio sites) were beautiful. They had strong typography, a palette with character, texture, careful detail and a clear personality. That is the bar.

AI-generated UI looks the same for every product: dark background, purple gradient, centered hero, three glass cards, emoji icons, filler copy. Hand-made UI looks like it could only belong to this one product.

Ask three questions of every output:

1. **Would a reviewer guess an AI made this?** If yes, find the tells and replace them.
2. **Could this layout be reused for a different product just by changing the words?** If yes, it isn't specific enough. Make choices that belong to this product.
3. **Would a good designer be proud to put this in their portfolio?** If no, it isn't finished. Add craft, not decoration.

## 1. Start from the product, not a template

Before writing any CSS, decide:

- **Who it's for and what they came to do.** A restaurant guest wants the menu, hours and a booking. A developer wants the code sample. Put that first.
- **A personality in three words.** For example "warm, rustic, generous" for a trattoria or "precise, calm, technical" for an API. Every choice below should serve those words.
- **One idea that makes it memorable.** A ledger-paper texture for an accounting tool, a menu set like a printed card, a hand-drawn underline, a big serif numeral, a striking photo crop. One strong idea beats ten effects.

## 2. Variety: never the default

The biggest sign of AI-made UI is sameness. The same structure, theme and components appear whatever the product. A bakery, a law firm, a SaaS dashboard and a music festival come out as the same page in different colours. Hand-made work varies because each designer made real choices for each project.

This section is for a new product or a new page with no look yet. Adding to a product that already has one is different: see section 8.

Changing colours on the same skeleton is not variety. Vary **structure**, **theme** and **components**.

### Choose deliberately on every axis
Before building, pick one option from each list below to suit the product. Write your picks down. Then check: if your picks match the common default (centered hero, card grid, sans-serif, dark or white theme), you have not chosen; go back and choose again.

Pick one main structure. A page may borrow a second for one section: a form-first booking page can open with a printed price board. When the task really is the obvious shape (a booking page is a form, a dashboard is a sidebar app), keep that shape and let the theme, type and signature component carry the character.

**Page structure**
- Editorial: masthead, single reading column, pull quotes and figures
- Magazine grid: mixed-size blocks of different shapes
- Printed object: the page imitates a menu, ticket, letter, receipt, label or poster
- Sidebar app: navigation rail plus a dense work area
- Split screen: a fixed image or statement on one side, scrolling content on the other
- Directory or table-first: the data is the page
- Long letter: one voice speaking to the reader, signed at the end
- Gallery: images lead, text in captions
- Docs: nav tree, content, code column
- Form-first: the task is the page, everything else supports it
- Timeline or schedule: time is the organising principle
- Full-bleed photo with a single panel for the main action

**Navigation**
Top bar, left rail, tabs that look like file tabs, a table of contents, an index page, footer-only, breadcrumbs, a sign or masthead with links beneath, a single back link.

**Theme**
Paper and ink, dark with one warm accent, saturated poster colour, earthy and natural, cool technical neutrals, high-contrast black and white, pastel print, rich jewel tones, newsprint. Choose from the personality, not from habit.

**Type pairing**
Serif display with serif text, serif display with sans text, grotesque throughout, a condensed poster face with a plain text face, a slab with a humanist sans, monospace accents for technical work.

**Signature component**
At least one element that is designed for this product rather than taken from a kit. Examples: a menu with dotted price leaders, a ledger table with a red margin, a boarding-pass ticket, a timetable, a specimen label, a stamp, a progress tracker shaped like the real process, a calendar of slots, a large typeset numeral.

### Keep varying
- When building several pages or several projects in a row, don't reuse the previous structure, theme or type pairing unless the user asks for consistency or it's the same product.
- Within one page, sections should take different shapes. Three identical cards in a row is a sign of not choosing; use it only when the content really is three equal things.
- Don't let this skill become its own template. Its easiest picks are cream paper, a split screen with a fixed coloured panel and a numbered contents list, and Rockwell headings with Gill Sans text. Agents given this skill chose the split screen for 8 of 18 products and Rockwell with Gill Sans for 9. Take one of these only when the product clearly calls for it, never as the safe choice, and reach as often for full-width layouts, photography, dark grounds, cool technical palettes and grotesque or serif type.
- Varied doesn't mean inconsistent. Within one product keep one palette, one type pairing and one voice, and vary the layout of sections.

## 3. Visual craft

### Typography (the biggest lever)
- Choose typefaces for the personality. Serifs (Georgia, Palatino, Baskerville, Caslon, Garamond, Lora, Crimson) for warmth, tradition and reading. Grotesques (Helvetica Neue, Franklin Gothic, Gill Sans, Futura, Avenir, Source Sans, Fira Sans) for clarity and precision. Pair at most two families; a monospace for code or figures can be a third.
- Write full font stacks with good fallbacks, e.g. `"Palatino Linotype", Palatino, "Book Antiqua", Georgia, serif`. Display faces such as Impact or Futura are missing on some systems, so end the stack with a face of the same shape (`Impact, "Haettenschweiler", "Arial Narrow Bold", sans-serif`) and check the page still looks deliberate in the fallback. Never let a display or text stack fall to a monospace: `Rockwell, "Courier New", serif` turns every heading into a typewriter on the many Windows machines without Rockwell. Rockwell and Gill Sans come with Microsoft Office, not with Windows; follow them with a face every system has, such as Georgia for a slab and Segoe UI or Helvetica for Gill Sans.
- Build a clear hierarchy with size, weight, case and spacing, not just size. Small caps or letter-spaced uppercase labels, italic subheads and old-style or tabular numbers all add polish.
- Body text 15–18px with line-height 1.5–1.7 and a measure of 55–75 characters.
- Use real typographic characters: curly quotes, apostrophes, en and em dashes, `&times;`, `&middot;`, `&hellip;`. Symbols such as ✂ ✓ → ★ are fine; add `&#xFE0E;` after one that a phone might draw as an emoji.

### Colour
- Build a palette with character from the personality: ink navy with brass, terracotta with olive and cream, forest green with paper white, oxblood with charcoal. Name the colours in your head.
- One or two strong colours, used with restraint, on a warm or neutral ground. Off-white, cream, paper or a deep tone all work.
- Light and dark are both fine. What matters is that the palette is specific to this product.

### Texture, depth and detail
These are where hand-made sites earn their quality:
- Rules and borders with intent: double rules, hairlines, dotted leaders on menus and price lists, a thick top border in the brand colour.
- Subtle texture: a faint paper grain, a soft inner shadow on inputs, a light gradient that imitates real material (a pressed button, a sheet of paper). Gradients are fine when they describe light on a surface, never as decoration.
- Small, crisp shadows that suggest real objects (`0 1px 0 rgba(255,255,255,.6) inset`, `0 1px 3px rgba(0,0,0,.15)`).
- Details people notice: a custom underline, a drop cap, a ribbon or stamp, a tab that looks like a real tab, ruled table rows, a pull quote, a framed photo with a caption.
- Imagery that belongs: real photo crops (use labelled placeholders sized correctly if none exist), illustrations or icons drawn in one consistent style.

### Layout
- Use a grid with intent. Asymmetry, a sidebar, a wide measure next to a narrow column and editorial layouts all read as designed.
- Vary the rhythm. Sections should differ in shape according to their content: a table here, a quote there, a photo spanning two columns.
- Density appropriate to the task. Dashboards and shops can be dense; a portfolio or restaurant can breathe.
- Left-align body text. Center only short, ceremonial elements like a title or a sign-off.

### Data
- Small charts can be built by hand in CSS or SVG, in the page's palette. Print the values as text beside the marks, and give a table when the reader needs to compare exact numbers.
- Tabular, lining numbers in tables and figures (`font-variant-numeric: tabular-nums`).

### States
An app spends much of its life loading, empty or wrong. Design these screens as carefully as the full one.
- Empty: say why it's empty and give the one action that fills it ("No orders yet today. Orders paid by M-Pesa appear here."), not an illustration and "Nothing here".
- Loading: keep the layout in place and say what is loading. A spinner over a blank page, or grey skeleton bars on every element, is the generated default.
- Error: say what went wrong and what to do, next to the thing that failed. Keep what the person typed.
- Long and odd data: a name of 40 characters, a figure in the millions, a list of one and a list of 500. Filters and sorting for any table longer than a screen.

### Small screens
Every page works from 360px wide upwards. This is part of the design, not an afterthought.
- `<meta name="viewport" content="width=device-width, initial-scale=1">`, and widths like `max-width: 960px` or `width: min(960px, 100% - 32px)` rather than fixed pixel widths.
- One or two breakpoints chosen where the content breaks, not at device sizes. Columns stack, sidebars become a top strip, wide tables scroll inside their own panel. Nothing makes the whole page scroll sideways.
- Keep the signature component on small screens. Redesign it to fit (a 6-day calendar becomes 3 by 2) rather than hiding it.
- Touch targets at least 40px high.
- Before finishing, check the widest things at 360px: a chart with one column per hour, a table of figures, a row of tabs, a long word in a big heading. These are what push a page sideways.

### Accessibility
Craft includes the people using a keyboard or a screen reader.
- Text contrast at least 4.5:1, and 3:1 for large text and the borders of inputs. Muted captions on tinted paper are where this usually fails.
- A `label` for every input, `button` for actions and `a` for navigation. Headings in order.
- A visible `:focus-visible` style on every interactive element, drawn in the palette.
- ARIA only where HTML can't say it: `role="status"` or `aria-live` on a message that updates, `aria-pressed` on a toggle, a text alternative for a chart. Not on elements whose HTML already says what they are.
- Wrap any animation in `@media (prefers-reduced-motion: no-preference)`.

### Interaction
- Hover and focus states that fit the material: a link underline that thickens, a button that presses in, a row that highlights. Always a visible focus style.
- Motion only where it explains something. Short (100–200ms), and never on scroll for decoration.

## 4. The AI tells to avoid

These mark a page as generated. Don't use them unless the user asks:

- Purple, violet or indigo as the default brand colour, especially on a near-black background
- Gradient text; decorative purple-pink-orange gradients; mesh and blob backgrounds; glow
- Glassmorphism and backdrop blur on cards
- The template page: centered hero with huge headline, subtext and two pill buttons, then three identical feature cards with an icon, a title and two lines
- Emoji as icons, bullets or decoration in headings (🚀 ✨ 💡 🔥)
- Pill-shaped everything; large uniform border radius on every element (keep most corners at 0–4px)
- Large soft floating shadows (`0 20px 50px`) and hover lift (`translateY(-4px)`) on every card
- Badges like "✨ New" or "Powered by AI"
- Filler copy: "Unlock", "Elevate", "Seamless", "Supercharge", "Effortless", "Next-gen", "cutting-edge", "world-class", "Get Started Today"
- Inter or Poppins with gray-500 body text as an unconsidered default
- Everything centered with identical spacing between identical sections
- Lorem ipsum or vague content where real, specific content belongs

Newer models avoid most of those, and have a quieter default instead. It is just as recognisable:

- `system-ui` for the text with a Georgia headline, chosen by habit rather than for the product
- A cream page with a full-width dark band (forest green, navy or rust) holding a big serif headline, one sentence and one small button
- Every section the same shape: a small uppercase label, a heading, then a row of equal boxes with a 1px border, 8-12px corners and a faint shadow
- A middle pricing plan raised and outlined as "most popular"
- Content that is specific in its nouns but generic in its structure: the right dish names in the wrong, interchangeable layout

## 5. Code that looks human

### Avoid
- A comment over every block (`<!-- Hero Section -->`, `/* ===== Buttons ===== */`)
- Comments that restate the code, or a tutorial tone
- Utility-class soup, unless the project already uses it
- Design-token systems far bigger than the page needs
- Wrapper `div`s and `aria-*` attributes added out of habit
- Generic names (`data1`, `handleClick2`, `card-container-wrapper`)
- Defensive code around things that can't fail; console logs with emoji

### Do
- Plain, well-organised CSS. Group rules by page area, with a few short custom properties for the palette if helpful.
- Short, meaningful class names: `.masthead`, `.menu`, `.dish`, `.price`, `.ledger`, `.btn`, `.btn-primary`, `.note`
- Semantic HTML where it is natural: `header`, `nav`, `main`, `article`, `table`, `figure`, `figcaption`, `form`, `label`
- Usually no comments at all. Write one only for a reason the code can't show (`/* Safari needs this for the sticky header */`), never to label a section
- Vanilla JS or a small library; short functions with plain names (`showError`, `loadOrders`, `toggleMenu`). Use `<script type="module">` so top-level names like `top`, `name` or `status` don't collide with the browser's own and stop the script
- With no backend, send a form to one plainly named function (`bookSlot`) that shows the result in the page. No `alert()`.
- Natural, consistent formatting. Not every rule needs to be on its own line.

### With a framework or component library
When the project uses React, Tailwind, shadcn/ui, Material UI or similar, use it; don't add plain CSS beside it. The library's defaults are what make pages look generated, so change them once, at the source:
- Set the palette, fonts, radius and shadows in the theme (the Tailwind config, the CSS variables shadcn/ui reads, the MUI theme), not by overriding each component.
- Pull repeated utility strings into a component or a small class rather than copying a line of 20 classes. A component per real thing on the page (`OrderRow`, `SlotPicker`), not per wrapper.
- Build the signature component yourself. Kit components are for the ordinary parts: inputs, dialogs, menus.

## 6. Content

Write specific, real-sounding content for the product: actual dish names and prices, real-looking dates and numbers, plain verbs on buttons ("Book a table", "Add to basket", "Read the docs"). Specific content is the fastest way to make a page look made by someone who knows the business.

Write for the place the product is in. Use its currency, the way people there pay (M-Pesa and KSh in Kenya, UPI and rupees in India, Pix in Brazil), its phone and address formats, its institutions and paperwork (a KRA PIN, an eTIMS receipt, a land registry search), its place names, holidays and languages. A Nairobi bakery doesn't price in dollars or ask for a ZIP code. When the user hasn't said where the product is, ask or infer it from what they did say.

Invented details (addresses, phone numbers, prices, people's names) are placeholders. Keep them plausible in the page, and list the ones the user must replace in your reply rather than in code comments.

## 7. Process

1. Decide audience, task, three-word personality and the one memorable idea.
2. Pick structure, navigation, theme, type pairing and signature component (section 2). Reject picks that match the common default.
3. Write the real content.
4. Lay out the page around the content, then decide how it reflows on a small screen.
5. Add craft: hierarchy, detail, texture, states, focus styles.
6. Remove every AI tell from section 4.
7. Reread the code as a reviewer and cut generated-looking comments, wrappers and names. Search the file for `/*`, `//` and `<!--`, and delete every comment that names a section.
8. Look at it. If you can render the page locally, with Playwright or another headless browser already installed or an editor's preview pane, view it at desktop width and at 360px. Don't open it in the user's own browser profile. Fix what you see: anything that scrolls sideways, overlapping text, edges that almost line up, low contrast, a missing focus ring, an empty or error state that was never designed. Then look again.
9. Check the three questions at the top. If it isn't portfolio-quality yet, refine the type and details before adding anything new.

## 8. Existing products and overrides

In a product that already has a look, the variety rules in section 2 are off. Don't redesign it. Use its palette, type, spacing, components and naming, even where you would have chosen differently, and make new screens look like they were always there. Apply the rest of this skill inside those limits: the craft, the states, small screens, accessibility, real content and human-looking code. If the existing look has an AI tell (a purple gradient hero, emoji icons), point it out in your reply and leave the change to the user.

If the user specifies a framework, design system, brand or style, follow it and apply these principles everywhere else.
