---
title: "HTML blocks and embeds"
slug: "html-and-embeds"
sidebar_position: 5
description: "The HTML block for embeds and hand-written markup, inline style and script tags, and what the canvas renders versus the published page."
---

Learn how to add an HTML block, edit its markup in the HTML dialog, embed a video or a map with an iframe, and know what the canvas shows compared with the published page.

## Add an HTML block

1. Open **Insert** in the left panel, or press Ctrl+Shift+I.
2. Drag **Embed** from the **Advanced** category onto the canvas. It appears in Layers as Embed HTML with a placeholder inside.
3. Alternatively, copy any HTML and paste it onto the canvas with nothing selected; Builder creates an HTML block around it.

## Edit the markup

1. Double-click the block, or right-click it and choose **Edit HTML**.
2. Replace the placeholder with your markup and click **Save**.
3. For small changes, select the block and use the **HTML** field in the **HTML Options** section of the properties panel; **Expand** opens the same dialog.

![The HTML dialog with an OpenStreetMap iframe embed](images/html-and-embeds-1.webp)

*The dialog asks before closing if the markup has unsaved edits.*

![The HTML Options section of the properties panel](images/html-and-embeds-2.webp)

*The HTML field can also be bound to page data through the plus icon next to its label.*

## Embed a video or a map

Any embed code from a third party works as the block's markup, for example an OpenStreetMap embed that marks an office:

```html
<iframe width="100%" height="100%"
  src="https://www.openstreetmap.org/export/embed.html?bbox=8.52,47.365,8.56,47.385&layer=mapnik&marker=47.3769,8.5417"
  title="Office in Zurich" style="border: 0"></iframe>
```

A video or a form from another service pastes in the same way. Set the block's own width and height in the properties panel and let the iframe fill it with `width="100%"` and `height="100%"`.

For the two common cases the Insert tab has [block templates](../canvas-and-blocks/block-templates.md) under **Media**: **YouTube** takes a video address as a prop and builds the embed for you, and **Video** is a [video block](../styling/assets.md) that plays a file with the **Video Options** section.

## Style and script tags inside the block

The markup is inserted into the published page as you wrote it, so a `<style>` or `<script>` tag inside the block works there. Two habits keep it tidy:

- Add a CSS class to the outer tag and start your selectors with it; a bare `p` rule in an HTML block styles every paragraph on the page.
- Write colors as `var(--token)` rather than fixed values. A [design token](../styling/design-tokens.md) has a light and a dark value, so the embed follows dark mode; a hex value does not.

## Canvas versus published page

On the canvas the block renders its markup, but any `<script>` inside it does not run, and an overlay catches clicks so you can select the block. On the [preview screen](../pages-and-publishing/preview-and-publish.md) and on the published page the scripts run and the overlay is gone.

Inline SVG pasted as an HTML block gets a **Convert to Image File** button in the properties panel once it grows past 20 KB, unless it uses `currentColor` or a design token, which uploads the drawing as a file and swaps in an image block.

## Frequently asked questions

**Why is my embed blank on the canvas?** Third-party scripts do not run there. Open the preview to check the result.

**Can I fill the block from page data?** Yes. Bind the **HTML** field through its plus icon to a key from the data script and the value replaces the markup; see [Binding data](../dynamic-content/binding-data.md). To keep the markup and fill parts of it, write Jinja as in [Use Jinja in an HTML block](../recipes/jinja-in-html.md).

**Can I nest blocks inside an HTML block?** No. An HTML block is a leaf; everything inside it is markup. Use a container with regular blocks when you need to edit the parts on the canvas.
