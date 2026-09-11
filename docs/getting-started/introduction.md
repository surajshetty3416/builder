---
title: "Introduction"
slug: "introduction"
sidebar_position: 1
description: "What Frappe Builder is, who it is for, and how these docs are laid out."
---

Frappe Builder is a visual website builder that runs on the Frappe Framework. You design pages on a canvas, publish them with one click, and the same site can pull live data from your Frappe database. Learn what Builder does, who it is for, and how to find your way around these docs.

![The Builder editor with the Fronds home page open](images/editor-tour-2.webp)

*The editor: toolbar, layers, canvas and properties panel.*

## What Builder does

- **A Figma-like editor.** Drag blocks onto a canvas, arrange them with flex and grid layouts, and style every property from a panel. No CSS is required, but developers can add it.
- **Responsive by design.** Desktop, tablet and mobile views sit side by side, and any style can be overridden per breakpoint.
- **Light and dark mode.** Sites follow the visitor's system preference, with a manual switch and per-token dark values.
- **A built-in CMS.** [Data scripts](../dynamic-content/data-script.md) fetch records from your doctypes, [collections](../dynamic-content/collections.md) render lists, and [dynamic routes](../dynamic-content/dynamic-routes.md) turn one page into a detail page for every record.
- **Components and design tokens.** Reuse a navbar or a card across pages as a [component](../components/overview.md), and retheme a whole site by editing a color or font [token](../styling/design-tokens.md).
- **Bob, the AI site builder.** Describe a page and [Bob](../bob/meet-bob.md) builds it in your site's own style, reusing your components and tokens, and asks before doing anything sensitive.
- **One-click publishing.** Publish, unpublish, restore a [version](../pages-and-publishing/version-history.md), add a [custom domain](../site/domains.md), and read page [analytics](../site/analytics.md) without leaving the editor.
- **Fast pages.** Builder ships only the HTML and CSS a page needs, so published pages score well on Lighthouse out of the box.

## Who it is for

- **Site builders** who want a marketing site, a landing page or a portfolio without writing code. Start with [Build your first site](first-site.md).
- **Developers** who want data-driven pages, scripting hooks, reusable components and pages that ship inside a Frappe app. Start with [Dynamic content](../dynamic-content/index.md) and [Code](../code/index.md).
- **Admins** who run the site: hosting, domains, users, redirects and indexing. Start with [Install and set up](install.md) and [Site](../site/index.md).

## How these docs are organized

The sidebar is grouped by feature. Each section opens with a short explainer, then task guides, then that feature's reference pages.

| Section | What you will find |
| --- | --- |
| Getting started | Installation, a tour of the editor, the first-site tutorial, templates, videos |
| Pages and publishing | The dashboard, folders, versions, publishing, page settings, SEO |
| Canvas and blocks | Selecting, adding and arranging blocks, block templates, shortcuts |
| Styling | Every properties panel section, responsive design, dark mode, design tokens, assets |
| Dynamic content | Data scripts, data binding, collections, dynamic routes, forms, protected pages |
| Components | Reusable blocks with props, scripts and their own data |
| Code | Page and global scripts, HTML embeds, the external editor, standard pages |
| Site | Site settings, domains, redirects, robots, users, analytics |
| Bob | What Bob can do, provider setup, approvals and revert |
| Help | Troubleshooting and the glossary |

:::tip[New here?]
Read [A tour of the editor](editor-tour.md), then follow [Build your first site](first-site.md). Twenty minutes later you will have a published page and know where everything lives.
:::

Builder is open source under the MIT license. The code lives at [github.com/frappe/builder](https://github.com/frappe/builder), and [frappe.io](https://frappe.io) itself is built with it.
