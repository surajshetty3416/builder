---
title: "Images, video and assets"
slug: "assets"
sidebar_position: 10
description: "The Assets panel, uploads, remote import, automatic WebP, image and video options, lazy loading."
---

Learn how to add images and video to a page, keep them light with automatic WebP conversion, and control how an image fits and crops.

## Add an image

1. Drag an image file from your computer onto the canvas. Dropped on a container it becomes a new image block; dropped on an image it replaces the picture; dropped on a container with Shift held it becomes the background.
2. Or press I, draw the image block, and pick a file in the popover that opens.
3. Or select an existing image, open **Image Options** and paste an address into **Image URL**.

![Image Options for the Lull arch photo](images/assets-1.webp)

*Serve Locally appears for a picture hosted elsewhere: it copies the file to your site as WebP so the page no longer depends on the other server.*

## Fit, crop and describe

1. Click the thumbnail in front of **Image URL** to open the image popover.
2. Choose **Fill & crop** to cover the block, **Fit** to show the whole picture, or **Stretch** to ignore its proportions.
3. With **Fill & crop**, drag the dot to set the focal point and use the zoom slider to crop tighter. The reset icon returns to the center.
4. Fill in **Alt Text** with what the picture shows, for screen readers and for the times it fails to load.

![The image popover with the focal point picker](images/assets-2.webp)

*The preview uses the block's own proportions, so the crop you set here is the crop the page shows.*

[Build a responsive image grid](../recipes/image-grid.md) crops a whole gallery this way.

## Keep images small

1. Click the gear in the toolbar, open **General** under Global and check **Auto convert images to WebP**. From now on every PNG or JPEG you upload is stored as WebP, and any side longer than 2048 px is scaled down.
2. For an image uploaded before, select it and click **Convert to WebP** under **Image Options**.
3. For an image hosted elsewhere, click **Serve Locally**. The copy is converted the same way.

![The Auto convert images to WebP switch](images/assets-3.webp)

*Uploads land in the site's file manager under Builder Uploads, and anyone can load them.*

## Add a video

1. Drop an `.mp4`, `.webm`, `.ogg` or `.mov` file on the canvas to add a video block, or drag **Video** from **Media** in the Insert tab. Use **YouTube** for a hosted video.
2. In **Video Options**, set **Video URL** and a **Poster** image shown before playback.
3. Toggle **Controls**, **Autoplay**, **Muted** and **Loop**. Browsers only autoplay a muted video.

## Icons and SVG

Paste SVG markup onto the canvas and it becomes an [HTML block](../code/html-and-embeds.md) whose code you can edit under **HTML Options**. An icon drawn with `currentColor` follows the block's **Text Color**, so one SVG works in light and dark mode. When an inline SVG grows past 20 KB and uses neither `currentColor` nor a design token, the section offers **Convert to Image File**, which uploads it and swaps the block for an image. Dropping an image file on an SVG block replaces it with an image block.

## Frequently asked questions

**Can an image differ in dark mode?** Yes. Click the plus icon in front of **Image URL** and choose **Dark Mode**. See [Light and dark mode](dark-mode.md).

**Where is the list of uploaded files?** In the site's file manager, outside Builder. The editor offers uploads and the URL field, not a browser of past uploads.

**Why is my image blurry after conversion?** The longest side is capped at 2048 px. Images used larger than that on screen should stay outside the automatic conversion.

**Can I bind an image to data?** Yes. **Image URL**, **Alt Text** and **Video URL** all accept a dynamic value from the plus menu; see [Binding data](../dynamic-content/binding-data.md).
