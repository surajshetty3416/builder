---
title: "Paste designs, images and SVG from the clipboard"
slug: "paste-from-clipboard"
sidebar_position: 11
description: "What the canvas accepts from the clipboard: blocks copied from another Builder site, images, inline SVG, plain text and HTML, and the Figma plugin hand-off if Builder handles its format."
---

Learn how the canvas turns whatever is on your clipboard into blocks: blocks copied from this or another Builder site, an SVG icon, HTML markup, an image file, CSS copied from Figma, or plain text.

## Blocks from another site

1. On the source site, select the blocks and press Ctrl+C, or open the main menu and choose **Copy Page** to take a whole page with its settings and scripts.
2. On the target site, select the container the blocks should land in and press Ctrl+V. With nothing selected they land in the root.
3. For a copied page, choose **Create New Page** or **Update Current Page** in the dialog that opens.

Copied blocks carry the [components](../components/overview.md) and [design tokens](../styling/design-tokens.md) they use. On another site a token is matched to an existing one with the same name, type and value, or created; components are created under new ids; and image and video addresses are made absolute so they still load. A toast then reports how many images and fonts still load from the original site, with **Import to this site** to copy them over. Copying a page also brings its page scripts. The same clipboard format is what the Copy to Frappe Builder browser extension writes when it captures a section of any web page.

## An SVG icon or HTML

1. Copy the markup, starting with `<svg` for an icon.
2. Select the container it should go in and press Ctrl+V. The markup becomes an HTML block, sized from the `width` and `height` attributes of the SVG.
3. Edit the markup later under **HTML Options**.

![A pasted SVG icon selected, with its markup in HTML Options](images/paste-from-clipboard-1.webp)

*An SVG that embeds a bitmap with an `<image>` tag is refused; paste it as PNG instead. Pasting onto a selected HTML block replaces that block's markup.*

An SVG over 20 KB that uses neither `currentColor` nor a token is offered as an upload instead, and becomes an image block. Any other text containing a tag is pasted as an HTML block too. See [HTML and embeds](../code/html-and-embeds.md).

## An image

1. Copy an image, from a file manager or a screenshot tool.
2. Select the container it should go in and press Ctrl+V. The file is uploaded and a new image block shows it.

![A pasted image selected on the canvas with its uploaded address in Image URL](images/paste-from-clipboard-2.webp)

*With an image block selected, the paste replaces that block's picture instead of adding one.*

## Styles from Figma

Select a text block, copy the CSS from Figma's inspect panel, such as `font-size: 32px; line-height: 120%;`, and press Ctrl+V. Builder applies the family, size, weight, line height, letter spacing, alignment, transform and color to the block, and drops a family of Inter, the default. On a container it applies width, height, shadow, background and radius. The Figma to Builder plugin, which turns whole frames into blocks, has its own documentation; see [Videos and learning resources](../getting-started/learning-resources.md).

## Plain text

Select a container and paste text with no tags: it becomes a new text block inside. While you are editing text, paste behaves as in any editor and goes into the text at the cursor.

## Frequently asked questions

**Nothing happened when I pasted.** Check that the editor is not read-only and that no text is being edited. A block copied from another site needs the browser's clipboard, so copy and paste in the same browser.

**Do pasted blocks keep their hover styles and breakpoints?** Yes. A block travels with its desktop, tablet, mobile and state styles, its attributes and its children.

**Can I paste into a component?** Not into an instance's blocks, which are locked. Paste beside the instance, or edit the component itself.

**Where do pasted images go?** To the site's file manager, like any upload. They are converted to WebP when **Auto convert images to WebP** is on in site settings; see [Images, video and assets](../styling/assets.md).
