---
title: "Code"
sidebar_position: 7
generated: true
---

- [Scripting, explained](overview.md): Global code, page code, block client scripts and data scripts: where each runs, in what order, and what it can reach.
- [How a page is rendered](how-a-page-renders.md): Architecture for developers: a page is a Builder Page document holding a block tree, publishing compiles blocks to HTML and CSS, a request runs the data script, Jinja fills the template, scripts load in order, caching and when it is cleared, where components and tokens are resolved.
- [Page scripts and styles](page-scripts.md): The Code panel, page-level JavaScript and CSS, ordering, and the public URLs they publish to.
- [Global scripts and styles](global-scripts.md): Site-wide JavaScript and CSS from Settings, and when to prefer a token or a component instead.
- [HTML blocks and embeds](html-and-embeds.md): Raw HTML, third-party embeds, YouTube and video templates, sanitizing rules, inline styles that must use var().
- [External editor](external-editor.md): Edit scripts in VS Code or a fork through the Frappe Script Editor extension.
- [Standard pages in your app](standard-pages.md): Mark a page standard, export it into an app, keep it in sync, and ship pages with an app install.
- [Client script API](client-script-api.md): window.page_data, element and props access, helpers available to page and component scripts.
- [Developer settings](developer-settings.md): External editor access, click emulation, and other switches on the Developer tab.
