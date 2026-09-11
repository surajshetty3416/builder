---
title: "Adding blocks"
slug: "adding-blocks"
sidebar_position: 2
description: "Drag from the Blocks panel, draw with the container, text and image tools, paste, and the search-blocks shortcut."
---

Learn how to put new blocks on a page: drag a [block template](block-templates.md) from the Insert tab, draw with the container, text and image tools, paste from the clipboard, and find any block again with search.

## Drag from the Insert tab

1. Press Ctrl+Shift+I, or click the plus icon in the tab strip, to open **Insert**.
2. Drag a card, for example **Button** under **Basic**, onto the page. A dashed blue line shows the slot it will take in the container under the pointer.
3. Release to add it. Hold Shift while you release to replace the block under the pointer instead.

![The Insert tab with the Basic and Structure categories](images/adding-blocks-1.webp)

*Cards are grouped by category: Basic, Structure, Typography, Basic Forms, Form parts, Media and Advanced. Type in Search Template to filter them by name.*

## Draw with the tools

1. Press C, or click the **Container** tool, then press on the page and drag out a rectangle. It becomes a child of the container under the pointer.
2. Press T for **Text** and click where the words should go. The new text block opens for typing straight away.
3. Press I for **Image**, draw the image block, then pick a file in the upload popover that opens.

![The toolbar with the Container tool active](images/adding-blocks-2.webp)

*The active tool is highlighted. After each draw the toolbar returns to Select, or press V to switch back yourself.*

## Fill a container

1. Double-click an empty container to add a centered text block inside it and start typing.
2. Double-click an image to pick a new file for it, or drag an image from your computer onto the canvas to add an image block where you drop it.
3. Drop an image file on an existing image to replace its source, or hold Shift and drop it on a container to use it as the background.

![A freshly drawn container selected at the end of the hero section](images/adding-blocks-3.webp)

*A drawn container gets a gray background so you can see it; change it under Style. Drawn narrower than 100 px it stretches to full width, shorter than 100 px it becomes 200 px tall.*

## Paste blocks

Select a block and press Ctrl+C, then select the block to paste into and press Ctrl+V. The copy goes inside the selected block or, when that block cannot hold children, its nearest container; with nothing selected it lands at the end of the page. Copied blocks carry their [components](../components/overview.md) and [design tokens](../styling/design-tokens.md), so they paste into another page or another site. An image on the clipboard becomes an image block and HTML becomes an [HTML block](../code/html-and-embeds.md). Copying with nothing selected offers to copy the whole page, settings and scripts included. [Paste designs, images and SVG from the clipboard](../recipes/paste-from-clipboard.md) covers every kind of paste.

## Find a block

1. Press Ctrl+Shift+F to open **Search Block**.
2. Type part of a block's text, name, style, attribute or class, then click a result to scroll the canvas to it.
3. Switch to **Find & Replace** to change text across every match, and tick **Search inside selected block only** to narrow the search.

![The Search Block popup with results for "brand"](images/adding-blocks-4.webp)

*The filter button limits results to Tag, Data, Content, Style, Attributes or CSS Classes.*

## Frequently asked questions

**Do I have to drag the cards?** Yes. Where you drop a card decides its container, so the Insert tab has no click-to-add. Drop it anywhere and move it later; see [Arranging and nesting blocks](arranging-blocks.md).

**How do I add a video?** Drag **Video** or **YouTube** from the Media category, or drop a video file onto the canvas.

**Can I add my own cards to the Insert tab?** Yes, by saving a block as a block template on a site in developer mode. See [Block templates](block-templates.md).

**Why did Ctrl+V paste nothing?** Paste is ignored while the cursor sits in a properties field or in a text block you are editing. Click the gray area beside the page first.
