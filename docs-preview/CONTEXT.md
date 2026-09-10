# Frappe Builder docs vocabulary

The reader-facing language for every page under `docs/`. Use the canonical term in prose and the exact UI label, in bold, when telling the reader where to click. Inside a step the label wins; everywhere else the canonical term wins. Terms are lowercase in prose unless they are a label.

## Product and places

**Builder**:
The product. "Frappe Builder" on first mention on a page, "Builder" after that.
_Avoid_: the builder, Builder app, page builder

**Site**:
Everything Builder publishes on one Frappe site: its pages, design tokens, components and settings.
_Avoid_: website, project, workspace

**Dashboard**:
The screen listing every page, opened at `/builder`. Its sidebar holds All Pages, Settings and the folders.
_Avoid_: home, page list, projects view

**Editor**:
The screen where one page is designed: toolbar, left panel, canvas and properties panel.
_Avoid_: builder view, designer, workspace

**Canvas**:
The center of the editor where the page renders and blocks are selected, drawn and moved.
_Avoid_: artboard, stage, frame

**Toolbar**:
The strip across the top of the editor holding the tools, the page title and route, settings, preview and publish.
_Avoid_: header, top bar

**Left panel**:
The panel beside the tab strip on the editor's left. Its tabs are named by their labels: Insert, Layers, Components, Code, Design Tokens, Bob AI.
_Avoid_: sidebar (the dashboard has one), left sidebar, drawer

**Properties panel**:
The panel on the editor's right that edits the selected block, arranged in sections. The product shows no title for it.
_Avoid_: right panel, style panel, inspector, settings panel

**Section**:
One collapsible group in the properties panel, named by its label: Layout, Style, Typography, Spacing, Options and so on.
_Avoid_: tab, group, accordion

**Property**:
One setting in the properties panel.
_Avoid_: prop (reserved for components), attribute (reserved for HTML attributes), style (the CSS editor)

## Pages

**Page**:
One route on the site, designed in the editor.
_Avoid_: Builder Page, document, screen, project

**Route**:
A page's address after the site's domain, such as `about` or `blog/:slug`. The Settings label is Page Route, the toolbar popover says Route.
_Avoid_: URL (only for a full public address), path, slug, permalink

**Dynamic route**:
A route with one or more variables, so one page serves many records.
_Avoid_: parameterized route, wildcard route, detail route

**Route variable**:
The `:name` part of a dynamic route, available to the data script. The Settings section is labeled URL Variables until the product renames it.
_Avoid_: URL variable, URL parameter, path param, query parameter (that is `?key=value`)

**Published**:
The state of a page whose live version is served to visitors. "Live" describes that version.
_Avoid_: deployed, online, public (reserved for access), active

**Unpublished**:
A page that is not served to visitors, whether never published or taken down.
_Avoid_: draft page, private page, hidden page, offline

**Draft**:
The working copy of a page holding edits since the last publish. A published page can have one, so draft is never a synonym for unpublished.
_Avoid_: draft page (for an unpublished page), working copy, unsaved changes

**Publish**:
Make the draft the live version. Unpublish takes the page down.
_Avoid_: deploy, go live, release, save (autosave keeps the draft)

**Preview**:
Open the draft on the preview screen as a visitor would see it. View Page, on the dashboard, opens the live page in a new tab.
_Avoid_: test, render, view draft

**Version**:
A saved copy of a page in Version History, made by publishing, by saving one by hand, or by Bob before an edit. Restoring a version replaces the draft.
_Avoid_: snapshot, revision, backup, checkpoint, history entry

**Revert**:
Undo one Bob edit by restoring the version saved before it.
_Avoid_: rollback, undo (the keyboard undo)

**Folder**:
A named group of pages on the dashboard.
_Avoid_: project, project folder, directory, collection

**Template**:
A finished page from the New page picker used as the start of a new page. Templates come in template groups, one group per sample site.
_Avoid_: page template, site template, theme, starter, kit

**Block template**:
A ready-made block or group of blocks from the Insert tab, such as Navbar, Hero or Footer. Always two words.
_Avoid_: template (alone), snippet, section, preset, element, widget

**Standard page**:
A page marked to be exported into a Frappe app so it ships with the app's code.
_Avoid_: exported page, app page, fixture

**Page settings**:
The Current Page group of the Settings dialog: title, route, meta, folder, access, standard page, head and body HTML.
_Avoid_: page options, page config

**Site settings**:
The Global group of the Settings dialog: home page, favicon, global script and style, images, language, developer options, AI.
_Avoid_: Builder Settings, global settings, project settings

**Home page**:
The page served at the site root.
_Avoid_: landing page, index, root page

## Blocks

**Block**:
The unit of a page on the canvas. Every block is a container, text, image, link, button, video, input, form or HTML block, named with a lowercase kind before "block".
_Avoid_: element, node, layer, widget, section, component

**Container**:
A block that holds other blocks and lays them out. Container, Text and Image are also the labels of the three drawing tools.
_Avoid_: div, box, wrapper, group, frame

**Root**:
The outermost container of a page, which cannot be deleted or moved.
_Avoid_: body, root block, page block, frame

**Nesting**:
Placing a block inside a container. The container is its parent, the blocks inside are its children.
_Avoid_: wrapping (that is the Wrap in Container action), grouping

**Layers**:
The tree of every block on the page, in the left panel's Layers tab.
_Avoid_: outline, tree view, structure, navigator

**Breakpoint**:
One of the three widths a page is designed for. The canvas shows a Desktop, Tablet and Mobile view of the page.
_Avoid_: device, viewport, screen size, responsive mode

**State**:
A condition a property can be styled for: On Hover, On Active, On Focus.
_Avoid_: pseudo-class, interaction state, variant

**Design token**:
A named color, font or dimension a site defines once and every block references, with a light and a dark value.
_Avoid_: variable, CSS variable, theme token, Builder Token, swatch

**Dark mode**:
The site's dark appearance, followed from the visitor's system or switched by hand.
_Avoid_: dark theme, night mode

**HTML attribute**:
A raw attribute set on a block's element.
_Avoid_: custom attribute, data attribute, property

**CSS class**:
A class name added to a block's element for custom CSS to target.
_Avoid_: class name, custom class, style class

**Custom CSS**:
Stylesheet rules written beyond the properties panel, in a page style, a global style or an HTML block.
_Avoid_: raw CSS, raw styles, inline styles

## Components

**Component**:
A block saved to be reused across pages, edited once and updated everywhere.
_Avoid_: symbol, master, reusable block, widget, partial

**Instance**:
One placed copy of a component on a page.
_Avoid_: usage, copy, reference, child component

**Prop**:
A named input a component exposes so each instance can differ.
_Avoid_: property, parameter, variable, argument, field

**Override**:
A change made on one instance only.
_Avoid_: local change, detached value

**Detach**:
Turn an instance back into plain blocks.
_Avoid_: unlink, break, eject

**Sync**:
Bring an instance up to date with blocks the component gained; Update to Latest Component moves a pinned instance to the newest version.
_Avoid_: publish component, refresh, propagate, push

## Dynamic content

**Data script**:
Python that runs on the server before a page renders and fills page data. Qualify only when needed: page data script, component data script.
_Avoid_: server script (a Frappe doctype), Python script, backend script, page script (that is JavaScript)

**Page data**:
The values a data script returns, exposed as `data`, that blocks bind to.
_Avoid_: context, payload, variables, page context

**Data key**:
The name of a page data value a block property is bound to, set in the Data Key section.
_Avoid_: binding, data binding, field, path, expression

**Collection**:
A block that repeats its children once per record of a list in page data. Turned on with Repeat Block or Convert to Collection.
_Avoid_: repeater, loop, list block, repeat block (the action), dynamic list

**Form**:
A form block whose inputs submit to a doctype. Verify against the form-support branch before writing.
_Avoid_: web form (a Frappe doctype), contact form (an example, not the concept)

**Protected page**:
A page that requires the visitor to be logged in, set with the Protected Page switch in page settings.
_Avoid_: private page, authenticated page, gated page, login-only page

## Code

**Client script**:
JavaScript that runs in the visitor's browser.
_Avoid_: JS, script (alone), frontend script

**Page script**:
A client script attached to one page from the Code tab. Page style is the matching CSS entry.
_Avoid_: page CSS, custom code, page client script

**Global script**:
The script in site settings that runs on every page. Global style is its CSS twin. The Settings labels are Client Script and Style.
_Avoid_: site script, theme CSS, global code, global client script

**Block client script**:
A client script attached to one block, with `this` as the block's element.
_Avoid_: block script, element script

**HTML block**:
A block whose HTML, CSS and JavaScript are written by hand, used for embeds.
_Avoid_: raw HTML, code block, embed block, custom HTML

**External editor**:
Editing a page's scripts in VS Code through the Frappe Script Editor extension, connected with an API key.
_Avoid_: VS Code integration, local editing, command line

**App**:
The Frappe app a standard page is exported into.
_Avoid_: module, package

## Bob

**Bob**:
The AI site builder in the Bob AI tab. "Bob" in prose, "Bob AI" only for the tab label.
_Avoid_: the AI, the assistant, Builder AI, agent, copilot, chatbot

**Session**:
One conversation with Bob about one page.
_Avoid_: chat, thread, conversation

**Approval**:
Bob's request for the reader's OK before a sensitive change, shown as "Needs your OK".
_Avoid_: permission, confirmation, pending action, pending setting

**Provider**:
The AI service Bob calls, with a key and a chosen model.
_Avoid_: API, backend, LLM, vendor

**Memory**:
Facts Bob keeps about the site across sessions. It has no UI yet, so it stays out of the docs until the Bob surface ticket releases it.
_Avoid_: context, notes, preferences
