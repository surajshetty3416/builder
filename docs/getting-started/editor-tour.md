---
title: "A tour of the editor"
slug: "editor-tour"
sidebar_position: 3
description: "The dashboard, toolbar, canvas, left panel tabs, properties panel and settings, one screenshot per area."
---

Builder has two screens: the dashboard, where your pages live, and the editor, where you design one page. This tour names every area so the guides that follow make sense on first reading.

## The dashboard

![The dashboard with four page cards and a Campaigns folder](images/editor-tour-1.webp)

*Every page on the site, newest first.*

The dashboard opens at `/builder`. Each card shows a page's preview, title and when it was last edited. A globe icon marks a page that is published and publicly accessible. The **New** button opens the template picker, the search box filters by title or route, and the icons on the right switch between grid, list and folder views.

The sidebar holds **All Pages**, **Settings** for the whole site, and your **Folders**. Opening a page card takes you into the editor. See [The dashboard](../pages-and-publishing/dashboard.md) for the full list of actions.

## The editor

![The editor with numbered areas](images/editor-tour-2.webp)

*1 Tools, 2 Page title and route, 3 Settings, preview and publish, 4 Left panel tabs, 5 Canvas, 6 Properties panel.*

### 1. Tools

The Builder logo opens the main menu: back to the dashboard, new page, duplicate, delete, theme, settings, shortcuts and help. Next to it sit four tools. **Select** (V) is the default. **Container** (C), **Text** (T) and **Image** (I) let you draw a new block straight onto the canvas.

### 2. Page title and route

The center of the toolbar shows the page title and its route. Click it to rename the page or change the route, and use the arrow to open the live page in a new tab.

![The toolbar](images/editor-tour-3.webp)

*Tools on the left, page in the center, actions on the right.*

### 3. Settings, preview and publish

The gear opens the settings dialog for the current page and the whole site. The play icon opens a [preview](../pages-and-publishing/preview-and-publish.md) of the draft. **Publish** puts the draft live and turns into **Publish Changes** once you edit again; the arrow next to it holds [**Version History**](../pages-and-publishing/version-history.md) and **Unpublish**.

### 4. Left panel tabs

The strip of icons on the left switches the panel beside it:

- **Insert** (Ctrl+Shift+I) lists [block templates](../canvas-and-blocks/block-templates.md) you can drag onto the canvas: buttons, navbars, heroes, grids, forms and more.
- **Layers** (Ctrl+Shift+L) is the [tree of every block](../canvas-and-blocks/layers.md) on the page. Use it to select containers you cannot click on the canvas, and to rename, hide or lock blocks.
- **Components** (Ctrl+Shift+A) lists the reusable [components](../components/overview.md) of this site.
- **Code** (Ctrl+Shift+K) is where [page scripts](../code/page-scripts.md), styles and the [data script](../dynamic-content/data-script.md) live.
- **Design Tokens** (Ctrl+Shift+V) opens the [token manager](../styling/design-tokens.md) for colors, fonts and dimensions.
- **Bob AI** (Ctrl+Shift+O) opens the panel where you build or edit with [Bob](../bob/meet-bob.md).

![The Insert tab with block templates](images/editor-tour-4.webp)

*The Insert tab, the usual starting point for a new section.*

### 5. Canvas

The canvas renders the page at a zoom level shown in the bottom pill. Scroll to pan, hold Ctrl or Cmd and scroll to zoom, and click the pill's icon to fit the page to the window. The small bar above the page toggles the canvas dark mode and shows or hides the desktop, tablet and mobile views. Click a block to select it, double-click text to edit it, and drag a block to move it.

### 6. Properties panel

Everything about the selected block is in the panel on the right, grouped into sections such as Layout, Typography, Style, Dimension and Spacing. The search box at the top jumps to any property by name. The plus icon next to a label sets a value for a state such as hover, or for one breakpoint only.

![The properties panel with a button selected](images/editor-tour-5.webp)

*The panel changes with the selected block; a button shows Link first.*

## Settings

![The settings dialog](images/editor-tour-6.webp)

*Page settings on top, site settings below.*

The settings dialog has two groups. **Current Page** covers this page's title, route, homepage flag, protection, indexing, code and meta tags. **Global** covers the whole site: favicon, users, global script and style, redirects, robots, domains, analytics, developer options and Bob's provider.

## Where to go next

Follow [Build your first site](first-site.md) to use each of these areas once, or open [Keyboard shortcuts](../canvas-and-blocks/keyboard-shortcuts.md) and press `?` inside the editor to see the full list.
