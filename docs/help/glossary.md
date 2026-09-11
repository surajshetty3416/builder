---
title: "Glossary"
slug: "glossary"
sidebar_position: 2
description: "Every term used in these docs, one line each, with a link to the page that explains it."
---

Every term these docs use, one line each, with a link to the page that explains it. The docs use the same word the product shows on screen; where the product shows a label, it is in bold.

## Places in the product

- **Builder**: the product. These docs say Frappe Builder once per page, then Builder.
- **Site**: everything Builder publishes on one Frappe site: pages, design tokens, components and settings. See [Site settings](../site/site-settings.md).
- **Dashboard**: the screen listing every page, opened at `/builder`. See [The dashboard](../pages-and-publishing/dashboard.md).
- **Editor**: the screen where one page is designed: toolbar, left panel, canvas and properties panel. See [A tour of the editor](../getting-started/editor-tour.md).
- **Canvas**: the center of the editor where the page renders and blocks are selected, drawn and moved. See [Working on the canvas](../canvas-and-blocks/canvas.md).
- **Toolbar**: the strip across the top of the editor with the tools, the page title and route, settings, preview and publish.
- **Left panel**: the panel on the editor's left, switched by the tabs **Insert**, **Layers**, **Components**, **Code**, **Design Tokens** and **Bob AI**.
- **Properties panel**: the panel on the editor's right that edits the selected block, arranged in sections. See [How the properties panel works](../styling/properties-panel.md).
- **Section**: one collapsible group in the properties panel, such as **Layout**, **Style** or **Typography**. See [Property reference](../styling/property-reference.md).
- **Property**: one setting in the properties panel.

## Pages

- **Page**: one route on the site, designed in the editor.
- **Route**: a page's address after the site's domain, such as `about` or `blog/:slug`. See [Page settings](../pages-and-publishing/page-settings.md).
- **Dynamic route**: a route with variables, so one page serves many records. See [Dynamic routes](../dynamic-content/dynamic-routes.md).
- **Route variable**: the `:name` part of a dynamic route, available to the data script.
- **Published**: a page whose live version is served to visitors. See [Preview and publish](../pages-and-publishing/preview-and-publish.md).
- **Unpublished**: a page that is not served to visitors, whether never published or taken down.
- **Draft**: the working copy of a page holding edits since the last publish. A published page can have a draft.
- **Publish**: make the draft the live version. **Unpublish** takes the page down.
- **Preview**: open the draft on the preview screen as a visitor would see it. **View Page** opens the live page from the dashboard.
- **Version**: a saved copy of a page in **Version History**, made by publishing, by saving one by hand, or by Bob before an edit. See [Version history](../pages-and-publishing/version-history.md).
- **Revert**: undo one Bob edit by restoring the version saved before it. See [Approvals, sessions and revert](../bob/approvals-and-revert.md).
- **Folder**: a named group of pages on the dashboard. See [Organize pages with folders](../pages-and-publishing/folders.md).
- **Template**: a finished page from the **New page** picker used as the start of a new page. Templates come in template groups, one per sample site. See [Start from a template](../getting-started/templates.md).
- **Block template**: a ready-made block or group of blocks from the **Insert** tab, such as **Navbar** or **Hero**. See [Block templates](../canvas-and-blocks/block-templates.md).
- **Standard page**: a page marked to be exported into a Frappe app so it ships with the app's code. See [Standard pages in your app](../code/standard-pages.md).
- **Page settings**: the **Current Page** group of the Settings dialog. See [Page settings](../pages-and-publishing/page-settings.md).
- **Site settings**: the **Global** group of the Settings dialog. See [Site settings](../site/site-settings.md).
- **Home page**: the page served at the site root.

## Blocks

- **Block**: the unit of a page on the canvas: a container, text, image, link, button, video, input, form or HTML block. See [Block types](../canvas-and-blocks/block-types.md).
- **Container**: a block that holds other blocks and lays them out.
- **Root**: the outermost container of a page, which cannot be deleted or moved.
- **Nesting**: placing a block inside a container, which becomes its parent. See [Arranging and nesting blocks](../canvas-and-blocks/arranging-blocks.md).
- **Layers**: the tree of every block on the page, in the **Layers** tab. See [The Layers panel](../canvas-and-blocks/layers.md).
- **Breakpoint**: one of the three widths a page is designed for, shown as the **Desktop**, **Tablet** and **Mobile** views. See [Responsive design](../styling/responsive.md).
- **State**: a condition a property can be styled for: **On Hover**, **On Active**, **On Focus**. See [Hover, focus and transitions](../styling/states-and-transitions.md).
- **Design token**: a named color, font or dimension defined once and referenced everywhere, with a light and a dark value. See [Design tokens](../styling/design-tokens.md).
- **Dark mode**: the site's dark appearance, followed from the visitor's system or switched by hand. See [Light and dark mode](../styling/dark-mode.md).
- **HTML attribute**: a raw attribute set on a block's element. See [Custom CSS and attributes](../styling/custom-css.md).
- **CSS class**: a class name added to a block's element for custom CSS to target.
- **Custom CSS**: stylesheet rules written beyond the properties panel, in a page style, a global style or an HTML block.

## Components

- **Component**: a block saved to be reused across pages, edited once and updated everywhere. See [Components, explained](../components/overview.md).
- **Instance**: one placed copy of a component on a page.
- **Prop**: a named input a component exposes so each instance can differ. See [Component props](../components/props.md).
- **Override**: a change made on one instance only.
- **Detach**: turn an instance back into plain blocks.
- **Sync**: bring an instance up to date with blocks the component gained. **Update to Latest Component** moves a pinned instance to the newest version. See [Create and reuse a component](../components/create-component.md).

## Dynamic content

- **Data script**: Python that runs on the server before a page renders and fills page data. See [Data script](../dynamic-content/data-script.md).
- **Page data**: the values a data script returns, exposed as `data`, that blocks bind to.
- **Data key**: the name of a page data value a block property is bound to, set in the **Data Key** section. See [Binding blocks to data](../dynamic-content/binding-data.md).
- **Collection**: a block that repeats its children once per record of a list in page data. See [Repeating content](../dynamic-content/collections.md).
- **Form**: a form block holding inputs and a submit button, whose values a client script sends to the site. See [Forms and inputs](../dynamic-content/forms.md).
- **Protected page**: a page that requires the visitor to be logged in. See [Protected pages and login](../dynamic-content/protected-pages.md).

## Code

- **Client script**: JavaScript that runs in the visitor's browser. See [Client script API](../code/client-script-api.md).
- **Page script**: a client script attached to one page from the **Code** tab. Page style is the matching CSS entry. See [Page scripts and styles](../code/page-scripts.md).
- **Global script**: the script in site settings that runs on every page. Global style is its CSS twin. See [Global scripts and styles](../code/global-scripts.md).
- **Block client script**: a client script attached to one block, with `this` as the block's element.
- **HTML block**: a block whose HTML, CSS and JavaScript are written by hand, used for embeds. See [HTML blocks and embeds](../code/html-and-embeds.md).
- **External editor**: editing a page's scripts in VS Code through the Frappe Script Editor extension. See [External editor](../code/external-editor.md).
- **App**: the Frappe app a standard page is exported into.

## Bob

- **Bob**: the AI site builder in the **Bob AI** tab. See [Meet Bob](../bob/meet-bob.md).
- **Session**: one conversation with Bob about one page.
- **Approval**: Bob's request for your OK before a sensitive change, shown as **Needs your OK**.
- **Provider**: the AI service Bob calls, with a key and a chosen model. See [Set up an AI provider](../bob/ai-provider.md).
