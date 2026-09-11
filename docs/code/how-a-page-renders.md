---
title: "How a page is rendered"
slug: "how-a-page-renders"
sidebar_position: 2
description: "Architecture for developers: a page is a Builder Page document holding a block tree, publishing compiles blocks to HTML and CSS, a request runs the data script, Jinja fills the template, scripts load in order, caching and when it is cleared, where components and tokens are resolved."
---

After this page you will be able to name what a page is stored as, say what publishing and a request each do, and decide whether a page is served from cache.

## One record per page

A page is a `Builder Page` record. Two fields hold the block tree as JSON: `draft_blocks`, which the editor autosaves into, and `blocks`, which the live page renders from. Each block carries its tag, its styles per breakpoint, its HTML attributes and CSS classes, its children, its data keys and, for an instance, the component and version it points at. The record also holds the route, the data script, the head and body HTML, the page script links and the meta fields; a colon in the route flags the page as dynamic.

![The Code tab of a template page, with the Page Data Preview below the two buttons](images/how-a-page-renders-1.webp)

*An empty Page Data Preview means the page has no data script.*

## What publishing does

**Publish** copies `draft_blocks` into `blocks`, clears the draft, keeps a version (the last 25 publishes, plus every version made by hand) and queues the preview screenshot. Nothing is compiled to a file: page scripts and styles became files when they were saved, and the HTML and CSS of the blocks are built on every request.

## What a request does

1. Builder's route resolver looks for a published page whose route matches the address exactly, then for a published dynamic route that matches, so `docs-blog/:slug` becomes a rule with a named variable. A fixed route beats a dynamic one, and a protected page stops here for a guest.
2. The data script runs, under Builder's smaller sandbox or Frappe's larger one when the bench sets `server_script_enabled`; its result is the page data, and `redirect` ends the request early.
3. The block tree becomes HTML and CSS. Every block gets a generated class such as `fb-1a2b3c4d`, and its styles go into one `<style>` block, tablet rules under a 1023px media query and mobile rules under 576px. An instance becomes its component's block at the pinned version, with its overrides merged in. A bound property becomes a Jinja placeholder with the designed value as fallback, a collection a `{% for %}` around its child, a condition an `{% if %}`. Fonts are collected on the way: a Google Font gets a stylesheet link, a User Font an `@font-face` rule, a font token its value from the token map.
4. The site's head and body HTML, then the page's, are rendered through Jinja with the page data in scope.
5. Meta tags come from the page's **Meta** pane, overridden by `data.metatags`; Frappe adds the `og:` and `twitter:` copies.
6. The whole content is rendered as one Jinja template with the page data in scope, which fills the placeholders, unrolls the collections and drops the hidden blocks.

## What the browser receives

The head links the reset stylesheet, the fonts, the page's own `<style>`, the token stylesheet at `/builder_assets/tokens.css`, the global style, each page style, and finally the head HTML. The body holds the blocks, then the block client scripts, the global script, the page scripts in Code tab order, `window.page_data`, `frappe.csrf_token` for a visitor with a session, and the body HTML. [Client script API](client-script-api.md) has the exact order.

## Caching and when it is cleared

Frappe keeps the rendered HTML of a route for thirty minutes, per language, but only when the address has no query string, the bench is not in developer mode, and the page is not marked uncacheable, which Builder does for any page with a dynamic route, a data script or page data. So only fully static pages are cached. A page whose route, published state, blocks or indexing flag changed clears its own route; a changed component clears every published page using it; **Disable Auto Dark Mode** clears the whole site. The token stylesheet is cached for ten days, until a token changes. A saved page script or style simply gets a new version query.

## Dark mode

The page declares `color-scheme: light dark`, and a token with a dark value is written as `light-dark(light, dark)`, so the browser follows the visitor's system setting; **Disable Auto Dark Mode** pins the page to light. The **Theme Switcher** block template sets `data-theme` on the `<html>` tag and remembers the choice in the browser. An image with a dark file becomes a `<picture>` with a dark source that a small script switches whenever `data-theme` changes; an image without one is dimmed slightly. See [Light and dark mode](../styling/dark-mode.md).

## Where to go next

[Data script](../dynamic-content/data-script.md) covers step two, [Binding blocks to data](../dynamic-content/binding-data.md) the placeholders of step three, and [Global scripts and styles](global-scripts.md) the HTML of step four. The source is `builder/builder/doctype/builder_page/builder_page.py`, from `BuilderPageRenderer` to `get_block_html`.
