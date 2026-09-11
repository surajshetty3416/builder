---
title: "Build a responsive image grid"
slug: "image-grid"
sidebar_position: 3
description: "A grid of images with equal cells, gap, object fit and a column count that changes per breakpoint."
---

Learn how to lay out photographs in a grid of equal cells, crop each picture to its cell, and change the number of columns for tablet and mobile.

## Here is one in the wild

Ridge, one of the template groups in the **New** picker, fills its home page with a mosaic of photographs.

![Ridge's mosaic section selected in the editor](images/image-grid-1.webp)

*Ridge builds each row as a stack of tiles with a percentage width, and stacks them for mobile. This recipe uses a grid instead, so one container holds every picture.*

## Set up the grid

1. Press C and draw a container the width of the page. In **Layout**, set **Type** to **Grid**, keep **Grid Type** on **Fixed**, and set **Columns** to `3` and **Gap** to `16`. Leave **Rows** unset so the grid adds them as pictures arrive.
2. Press I and draw an image inside the grid, or drop image files from your computer onto the container; each file becomes an image block in the next cell.
3. Select an image, set **Width** to `100%` and a fixed **Height** such as `240`, then select the others and give them the same values.

![The grid selected with three fixed columns and six photographs](images/image-grid-2.webp)

*Children fill the cells in order. Select one and set Col Span to let a feature picture take two cells.*

## Crop every picture to its cell

1. Select an image and click the thumbnail in front of **Image URL** under **Image Options**.
2. Choose **Fill & crop** so the picture covers the cell whatever its proportions. Drag the dot to move the focal point and use the slider to crop tighter.
3. Fill in **Alt Text** for each picture.

![The image popover with Fill & crop chosen and the focal point in the center](images/image-grid-3.webp)

*Fit shows the whole picture and leaves gaps; Stretch ignores the proportions. See [Assets](../styling/assets.md).*

## Change the columns per breakpoint

1. Click the tablet icon in the bar above the page and click inside the tablet view. Select the grid and set **Columns** to `2`.
2. Click the phone icon, click inside the mobile view, select the grid and set **Columns** to `1`.
3. Switch back to the desktop view. It still shows three columns.

![The mobile view with the grid at one column](images/image-grid-4.webp)

*The Gap is shown in gray because it is inherited; only Columns is stored for each narrower breakpoint.*

## Frequently asked questions

**Can the grid pick the column count itself?** Yes. Set **Grid Type** to **Auto** and give an **Item Width**; Builder fits as many columns of that width as the row allows, so the grid reflows without overrides. See [Layout and spacing](../styling/layout-and-spacing.md).

**How do I keep the cells square?** Leave **Height** unset, open **More Styles**, click **Add CSS property** and set `aspect-ratio` to `1 / 1` on each image. See [Size and position](../styling/size-and-position.md).

**Why are my pictures blurry or slow?** Large uploads are converted to WebP and scaled to 2048 px when **Auto convert images to WebP** is on in site settings. For a picture hosted elsewhere, click **Serve Locally** to copy and convert it.

**Can the grid come from a data script?** Yes. Build one cell, right-click it and choose **Repeat Block**, then bind the image's **Image URL** to a field of the list. See [Collections](../dynamic-content/collections.md).
