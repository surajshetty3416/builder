---
title: "Scripting, explained"
slug: "overview"
sidebar_position: 1
description: "Global code, page code, block client scripts and data scripts: where each runs, in what order, and what it can reach."
---

After this page you will be able to name the kinds of code a page can carry, say where each one is written and when it runs, and decide which one a change belongs in.

## The kinds of code

| Kind | Language | Written in | Reach |
| --- | --- | --- | --- |
| Data script | Python | **Code** tab, **Data Script** | One page, on the server, before the page renders |
| Page script and page style | JavaScript, CSS | **Code** tab, **Client Script** | Every page the script is attached to |
| Global script and global style | JavaScript, CSS | **Settings**, **Global**, **Code** | Every page on the site |
| Block client script | JavaScript, CSS | **Code** tab while editing a component or block template | One block, with `this` as the block's element |
| HTML block | HTML with inline `<style>` and `<script>` | The HTML dialog | The block itself |
| Head and body HTML | HTML | **Settings**, **Code**, at site level and page level | The head or the end of the body |

The data script is the only one that runs on the server. It fills page data, which blocks bind to and which the browser receives as `window.page_data`. Everything else is client code and runs in the visitor's browser. See [Data scripts](../dynamic-content/data-script.md) for the server side; the rest of this section covers the client side.

## What Builder does with each kind

A page script or page style is a record of its own. When you save it, Builder minifies JavaScript, compresses CSS, writes the result to a file under `/files/page_scripts` or `/files/page_styles`, and gives it a new version query so browsers fetch the fresh copy. A page links these files by address, so one script can be attached to any number of pages and edited once. The global script and global style work the same way, from the site settings.

A [block client script](../components/scripts-and-css.md) is different. On the published page every distinct block client script becomes one function in a `<script>` tag at the top of the page, and each block that uses it gets a one-line call placed right after the block's own markup. The function receives `component_data` and `props`, and `this` is the block's element. Block CSS is placed inside an `@scope` rule within the block, so its selectors cannot reach outside it.

An [HTML block](html-and-embeds.md) is inserted as you wrote it. Inline `<style>` and `<script>` tags stay in the markup and the browser handles them as it would on any page.

[Head and body HTML](global-scripts.md) are appended to the head and to the end of the body. The site's entries come first, then the page's. Both are rendered as templates with page data available, so a `{{ title }}` inside them is replaced.

## Order on the published page

1. The head links the fonts, the [design token](../styling/design-tokens.md) stylesheet, the global style, then each page style in the order shown in the Code tab, and ends with the site and page head HTML.
2. The body holds the blocks; a block client script runs as soon as its block's markup has been parsed.
3. After the blocks come the global script, then the page scripts in order.
4. `window.page_data` is set next, so a page script that needs it should wait for `DOMContentLoaded`.
5. The site and page body HTML close the body.

Because a page style loads after the global style, a page can override a global rule with the same selector. Because a block client script runs before `window.page_data` exists, it should read component data and props rather than page data.

## Canvas versus preview

The canvas is a design surface, not a browser tab. Page scripts, page styles, the global script and the global style are not applied there; they run on the [preview screen](../pages-and-publishing/preview-and-publish.md) and on the published page. An HTML block shows its markup on the canvas, but a `<script>` inside it does not run until preview. Block client scripts do run on the canvas, inside a sandbox whose strictness you choose in the developer settings, so a component can look right while you work on it.

## Where to go next

Start with [Page scripts and styles](page-scripts.md) for the Code tab, then [Global scripts and styles](global-scripts.md) for the site-wide entries. [Client script API](client-script-api.md) lists exactly what each kind of script can reach and when it runs, and [Developer settings](developer-settings.md) explains the sandbox modes.
