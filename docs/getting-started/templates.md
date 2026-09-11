---
title: "Start from a template"
slug: "templates"
sidebar_position: 6
description: "Browse template groups, preview a page, create a page from a template, and import a whole group."
---

Learn how to browse the template gallery, preview a template at each breakpoint, create a page from it, and import a whole group of pages at once.

Templates come in groups. A group is a small, complete site: a home page plus two or three inner pages that share a navbar, a footer, components and design tokens. Every group has been built in Builder itself, so everything in it can be edited.

## Browse the gallery

1. On the dashboard, click **New**.
2. Use the category chips (**Marketing**, **Local business**, **Portfolio**, **Editorial**, **Fashion**, **Technology**) to narrow the list, or leave **All** selected.
3. Hover a card to reveal **Select Template** and **Preview**.

![The template gallery with category chips](images/templates-1.webp)

*The first card, Start from scratch, creates a blank page.*

## Preview a template

1. Click **Preview** on a group card, or on a page inside a group.
2. Use the desktop, tablet and phone icons at the top to see the page at each breakpoint.
3. Click **Use template** in the preview to create a page from it, or **Back** to keep browsing.

![A template preview with breakpoint icons and the Use template button](images/templates-3.webp)

*The preview is the real page, rendered live.*

## Create a page from a template

1. Click a group card to open its pages.
2. Hover the page you want and click **Use template**.
3. The editor opens on your new page. Its title matches the template; change the title and route from the gear icon under **General**.

![The Fronds group with its three pages](images/templates-2.webp)

*Blank Page inside a group starts an empty page, the same as Start from scratch.*

The new page is yours. Components used by the template, such as the navbar and footer, are added to your site's [**Components**](../components/overview.md) tab, and its colors and fonts appear in the [**Design Tokens**](../styling/design-tokens.md) manager, so later pages can reuse them.

## Import a whole group

1. Open the group and click **Use all N pages** in the top-right corner.
2. Builder creates every page and returns you to the dashboard.
3. Open each page and set its route. Links between the pages in the templates use relative routes such as `about` and `contact`, so keep those names or update the links.

:::tip[Folders]
If a folder is selected on the dashboard when you click **New**, the pages created from a template land in that folder. See [Organize pages with folders](../pages-and-publishing/folders.md).
:::

## Frequently asked questions

**Does using a template link my page to the template?** No. The page is a copy. Updates to the template gallery do not change pages you have already created.

**Why does the picker open on the group I looked at last time?** It remembers your last group and category. Click **Back to all templates** to return to the gallery.

**Where do templates come from?** The gallery is served from a central Builder Hub, so it is the same on every site and grows without an app update. Self-hosted sites need outbound access to reach it; if the list is empty, check that the site can reach `preview.frappe.cloud`.

**Can I turn my own pages into a template?** Not from the gallery. Save a selection of blocks as a block template instead, see [Block templates](../canvas-and-blocks/block-templates.md), or convert a section into a [component](../components/index.md).
