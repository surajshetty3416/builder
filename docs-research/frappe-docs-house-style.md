# Frappe docs house style: what exists and what Builder should inherit

Sampled 2026-09-10, read-only.

## (a) Answer

There is no Frappe-wide documentation style guide. The only written page convention is the ERPNext GitHub wiki page "Page format for ERPNext docs" (35 revisions, last edited 2026-02-09): a Desk DocType template with a bold one-line definition, navigation breadcrumb, numbered H2s (Prerequisites, How to create, Features, Related Topics) and screenshot rules. Frappe HR follows it; the framework docs and Frappe CRM do not. The frappe/frappe PR template links a documentation-guidelines wiki page that no longer exists, `frappe_docs` is archived, and the live "Contribute to Documentation" pages cover the Wiki editing workflow only. The house style that does exist is the Frappe Wiki app itself: front matter, "On this page" TOC, prev/next, "Last updated", "Was this helpful", `:::note` callouts. Builder should inherit that chrome and the ERPNext screenshot discipline, borrow CRM's second-person voice and captioned screenshots, and switch to Framer's task-first openers, bold-UI-name step lists, per-feature grouping, and FAQ tails.

## (b) Written conventions found

| Source | What it says | Status |
|---|---|---|
| [Page format for ERPNext docs](https://github.com/frappe/erpnext/wiki/Page-format-for-ERPNext-docs) | Front matter (title, metatags), bold one-line definition, intro with a use case, `Home > Module > Page` breadcrumb, H2s `1. Prerequisites`, `2. How to create`, `3. Features` (H3 `3.1`), `4. Other cases`, `5. Related Topics`. Screenshots: realistic names, demo company "Unico Plastics Inc.", red `#EE0000` box for highlights, show sidebar and breadcrumbs, crop tight. Avoid GIFs; video for complex processes; stills otherwise. American English. Module tree Introduction / Setup / Features / Settings / Reports / Tools. | Live, edited 2026-02-09 |
| [frappe/frappe PR template](https://github.com/frappe/frappe/blob/develop/.github/PULL_REQUEST_TEMPLATE.md) | "Documentation Guidelines => github.com/frappe/erpnext/wiki/Updating-Documentation" | Dead link; redirects to the wiki home |
| [frappe/frappe CONTRIBUTING.md](https://github.com/frappe/frappe/blob/develop/.github/CONTRIBUTING.md), [erpnext CONTRIBUTING.md](https://github.com/frappe/erpnext/blob/develop/.github/CONTRIBUTING.md) | Issue and PR etiquette only (screenshots, bullet points) | No docs guidance |
| [frappe/frappe_docs](https://github.com/frappe/frappe_docs) | Archived; README points to `frappeframework.com/contribute` | That URL returns HTTP 417 |
| [Contribute to Documentation for Frappe Apps](https://docs.frappe.io/framework/user/en/how_to_contribute), [wiki-v2/how-to-contribute](https://docs.frappe.io/wiki-v2/how-to-contribute) | Login, edit, submit, reviewer approves; media upload steps | Process only, no style rules |
| [How to contribute ERPNext documentation [WIP]](https://github.com/frappe/erpnext/wiki/How-to-contribute-ERPNext-documentation%5BWIP%5D) | Git workflow for the old in-repo `erpnext/docs` folder | Obsolete |
| [frappe/wiki](https://github.com/frappe/wiki) README, ARCHITECTURE.md, CLAUDE.md, prd.md, `.github/instructions/*` | Engineering docs and copied library docs for coding agents | No writing guide |

Wiki app conventions (frappe/wiki): `.md` export front matter `title`, `space`, `url`, `updated`; `wiki/templates/wiki/document.html` renders prev/next, "Last updated", an optional feedback widget, and `includes/toc.html`; `callout-markdown.js` parses `:::note|tip|caution|danger[Optional Title]` fences. The live Builder page shows "On this page", "Was this helpful", "Last updated 8 months ago", "edit page", and a breadcrumb.

## (c) Sampled pages

Words exclude image markup; "Opens with" is the first sentence.

| Page | Words | Headings | Opens with | Person / tense | Media | Callouts | Code | Links |
|---|---|---|---|---|---|---|---|---|
| [builder/introduction](https://docs.frappe.io/builder/introduction) | 319 | H2 x1, H3 x5 | Definition ("Frappe Builder is a low-code website builder") | 2nd, marketing ("Whether you're a designer") | 1 hero mp4 | 0 | 0 | 8 |
| [builder/setting-up](https://docs.frappe.io/builder/setting-up) ("Learning Resources") | 66 | H3 x2 | Heading "Streams" | none | 3 YouTube embeds | 0 | 0 | 0 |
| [builder/data-script](https://docs.frappe.io/builder/data-script) | 568 | H2 x4, H3 x6, one H4 | Purpose statement ("essential for retrieving...") | 2nd | 0 screenshots | 0 | 10 | 2 |
| [builder/external-editor](https://docs.frappe.io/builder/external-editor) | 179 | H2 x2, H3 x1 | Task ("You can edit builder scripts in VS Code") | 2nd | 4 PNG, dialog and popup crops (2166x1538, 1238x848), unannotated, uncaptioned | 0 | 0 | 1 |
| [crm/lead](https://docs.frappe.io/crm/lead) | 557 | H2 x5 | Definition ("A lead is someone who...") | 2nd present ("you" x28) | 5 PNG + 1 mp4; full-window 2940x1546, sidebar visible, italic captions | 0 | 0 | 2 |
| [crm/setting-up](https://docs.frappe.io/crm/setting-up) | 308 | H3 "Step 1..." x2 + H2 x2 | Task context ("you'll be walked through a quick setup") | 2nd | 5 PNG, captioned | 0 | 0 | 0 |
| [crm/custom-script](https://docs.frappe.io/crm/custom-script) | 548 | H2 x6, H3 x10 | Capability ("you can automate lead creation") | 2nd + "we'll focus on" | 5 unique PNG (9 refs), cropped strips 2878x564 | 0 | 5 | 2 |
| [hr/leave-application](https://docs.frappe.io/hr/leave-application) | 717 | 6 setext H2s as `**1. Prerequisites**`, H3 x1 | Bold definition + `> Home > ... > Leave Application` breadcrumb | mixed 2nd / 3rd | 5 PNG at 1162px, Desk form crops, breadcrumb visible | 13 blockquote lines | 0 | 16 |
| [hr/attendance](https://docs.frappe.io/hr/attendance) | 328 | 6 setext H2, H3 x1 | Same template | mixed | 1 PNG + 1 GIF | 2 | 0 | 10 |
| [hr/shift-management](https://docs.frappe.io/hr/shift-management) | 60 | none | Definition | 2nd | 0 | 0 | 0 | 6 (hub list) |
| [framework tutorial/create-an-app](https://docs.frappe.io/framework/user/en/tutorial/create-an-app) | 372 | 4 setext H2 | One-line imperative summary ("Create a Frappe app scaffold using the bench CLI.") | "we" + 2nd | 0 | 0 | 4 shell | 1 |
| [framework api/document](https://docs.frappe.io/framework/user/en/api/document) | 1500 | H2 x33 (one per function) | Definition | 3rd | 0 | 6 (`>` notes) | 37 | 0 |
| [framework introduction](https://docs.frappe.io/framework/user/en/introduction) | 341 | H2 x5 | "What is Frappe Framework?" | "we believe" | 1 hero PNG | 0 | 0 | 4 |

Sidebars: Builder 4 pages (Get Started, Scripting); CRM 39 links (Getting Started, Settings, Core Records...); HR 147 links, one per DocType; Framework 231 (guides 71, bench 31, basics 23, api 22).

Framer benchmark (sitemap: 294 help URLs, 1908 developer URLs):

- [How to use branches in Framer](https://www.framer.com/help/articles/how-to-use-branches-in-framer/) and [Using layout templates](https://www.framer.com/help/articles/using-layout-templates/): how-to H1, one-sentence deck ("Learn how to create reusable page layouts..."), 1 to 2 concept paragraphs, H3 task sections each opening "To create a layout template:" then an `<ol>` of one-sentence steps with UI names in `<strong>` ("click the **+** icon next to **Template**"), 3 to 5 images at 3840x2160, a closing `## FAQ`, 540 to 800 words.
- [Get started category](https://www.framer.com/help/get-started/): one of 16 categories; lists each article title with its "Learn how to..." deck.
- [Developers](https://www.framer.com/developers/plugins-introduction): sidebar grouped per area (Plugins, Server API, Fetch, Components, Overrides), each with Introduction / Quick Start / Reference / FAQ or Examples; page is H1, two paragraphs, "Let's build" CTA, "Core Features" list, prev/next.

## (d) Inherit or differ

Inherit:

1. Wiki app chrome as-is: front matter, TOC, prev/next, "Last updated", feedback widget, `:::` callouts. It is the platform every Frappe space shares.
2. ERPNext screenshot rules: realistic names and data; crop tight but keep enough chrome to orient; stills by default, video for multi-step flows, no GIFs (HR still ships one). American English.
3. CRM voice: second person, present tense; an italic caption under every screenshot; full-window captures with the app sidebar visible; 300 to 600 words per page.
4. Framework tutorial opener: a one-line imperative summary first ("Create a Frappe app scaffold using the bench CLI.").
5. Framework reference shape: one H2 per function with signature and code block (api/document: 33 H2, 37 code blocks); the target for generated reference.

Differ (Framer target, no-code readers first):

1. Open with the task, not the definition. CRM lead, HR, framework intro and builder data-script all open with "X is..."; Framer opens with a how-to H1 plus a "Learn how to..." deck. Keep definitions to one Introduction page per feature.
2. Steps as numbered single-sentence lists with bold UI names, one screenshot per step group. CRM lead narrates in paragraphs, HR uses bold numbered headings, and builder/external-editor's image breaks its list numbering (1 to 3, image, then 4).
3. Drop ERPNext's numbered headings (`1. Prerequisites`, `3.1`) and Desk breadcrumb blockquote; Builder tasks happen in the editor, not at a Desk route. Use ATX `##`/`###`, never setext underlines.
4. A screenshot on every UI page at one 16:9 frame (Framer: 3840x2160). builder/data-script has none, builder/introduction relies on a video, and Builder samples mix 2166x1538, 1238x848 and 2940x1546. Skip the red `#EE0000` box; no sampled CRM or Builder screenshot uses it.
5. End guides with `## FAQ` (H3 questions) instead of, or beside, "Related Topics" link lists.
6. Sidebar by feature area with Introduction / Guides / Reference inside each (Framer developers), not HR's flat 147-DocType list or Builder's two groups.
7. Hub pages list title plus one-line deck (Framer categories), not bare link lists (hr/shift-management, 60 words).
8. Punctuation: CRM lead uses en dashes, Framer's plugin page uses em dashes in its Core Features list; Builder docs use neither (project rule).

## (e) Sources

Repos (via `gh api`): [frappe/wiki](https://github.com/frappe/wiki): `README.md`, `ARCHITECTURE.md`, `CLAUDE.md`, `prd.md`, `.github/instructions/`, `wiki/templates/wiki/document.html`, `frontend/src/components/tiptap-extensions/callout-markdown.js`, `specs/callout_container_node.md`. [frappe/frappe](https://github.com/frappe/frappe): `.github/CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `AGENTS.md`, `code_review.md`. [frappe/erpnext](https://github.com/frappe/erpnext): `.github/CONTRIBUTING.md`, GitHub wiki index. [frappe/frappe_docs](https://github.com/frappe/frappe_docs): `README.md`.

Pages: raw markdown at `<url>.md` for every docs.frappe.io page linked above, plus [hr/introduction](https://docs.frappe.io/hr/introduction), [crm/introduction](https://docs.frappe.io/crm/introduction), [framework tutorial index](https://docs.frappe.io/framework/user/en/tutorial). Screenshots viewed: docs.frappe.io `/files/image181b34.png`, `/files/image6b2da2.png`, `/files/image7ce865.png`, `/files/Screenshot 2025-05-14 at 4.22.39 PM.png`; `frappehr.com/files/leave-app.png`.

Framer: [help](https://www.framer.com/help/), [sitemap.xml](https://www.framer.com/sitemap.xml), [developers](https://www.framer.com/developers/), [fetch-introduction](https://www.framer.com/developers/fetch-introduction), and the pages linked above.
