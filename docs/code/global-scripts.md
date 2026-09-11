---
title: "Global scripts and styles"
slug: "global-scripts"
sidebar_position: 4
description: "Site-wide JavaScript and CSS from Settings, and when to prefer a token or a component instead."
---

Learn how to run one script and one stylesheet on every page of the site, add tags to the head and body of every page, and tell when a design token or a component is the better tool.

## Open the Code pane of the site settings

1. Click the gear icon in the toolbar to open **Settings**.
2. Under **Global**, click **Code**.
3. Scroll past the two HTML editors to **Client Script** and **Style**.

![The Client Script and Style editors in the site settings](images/global-scripts-1.webp)

*An editor saves when it loses focus; there is no Save button on this pane.*

## Write the global script and style

The global script and global style live in the site settings and are treated like a [page script and page style](page-scripts.md) that every page attaches. On save, Builder writes them to `/files/page_scripts/builder-asset-script.js` and `/files/page_styles/builder-asset-style.css` with a fresh version query, and every page links them before its own page scripts and styles. Clearing an editor deletes its file.

Like page scripts, the global script and global style run on the [preview screen](../pages-and-publishing/preview-and-publish.md) and on the published page, not on the canvas.

## Add head and body HTML

The two editors at the top of the pane take HTML markup rather than code:

- **\<head\> HTML** is appended to the end of the head, after the page's stylesheets. Use it for meta tags, link tags and scripts that must load early.
- **\<body\> HTML** is appended to the end of the body, after the page scripts and after `window.page_data`. Use it for analytics tags and other scripts that should not block rendering.

A page has the same pair under **Current Page**, **Code**. On the published page the site's entries come first and the page's follow. Both are rendered as templates with page data available, so a `{{ title }}` in either is replaced with the page title. [Add structured data with JSON-LD](../recipes/structured-data.md) fills a head script this way.

:::note[Loading a library]
A `<script src>` tag in the head or body HTML is the way to load a library from a CDN. Page scripts and the global script are always plain files of your own code.
:::

## When to reach for something else

- A color, font or dimension that should change everywhere belongs in a [design token](../styling/design-tokens.md), not in a global style. Tokens have a light and a dark value and show up in the properties panel.
- A block that should look the same on every page belongs in a [component](../components/overview.md); edit it once and update every instance.
- CSS that only one page needs belongs in a page style, so it loads only there. See [Custom CSS](../styling/custom-css.md) for the options.

## Frequently asked questions

**Which loads first, the global style or a page style?** The global style. A page style loads after it, so a page rule with the same selector wins.

**Why does my change not show on the canvas?** The canvas does not apply the global script or global style. Open the preview, where every client script and style runs.

**Do the head and body HTML apply to the preview too?** Yes. They are part of the rendered page whether it is served as a preview or as the live version.

**Where do I put a cookie banner or an analytics tag?** In **\<body\> HTML** under **Global**, so it runs on every page after the content has loaded. Builder's own analytics needs no tag; see [Analytics](../site/analytics.md).
