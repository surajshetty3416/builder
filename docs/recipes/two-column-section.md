---
title: "Build a two-column section that stacks on mobile"
slug: "two-column-section"
sidebar_position: 2
description: "A text and image split with flex or grid on desktop that stacks on tablet and mobile with per-breakpoint overrides."
---

Learn how to build a section with text on one side and a picture on the other, and make the two halves stack one above the other on phones with a single override.

## Here is one in the wild

Field, one of the template groups in the **New** picker, opens with a row of three columns: the lead story, its photograph and a list of briefs. On mobile the same row runs top to bottom.

![Field's front page section selected, with Direction set to a row](images/two-column-section-1.webp)

*The row is a stack with a right-arrow Direction and a Gap of 28. Field stores a down-arrow Direction for mobile and nothing else.*

## Build the row

1. Press C and draw a container the width of the page.
2. In [**Layout**](../styling/layout-and-spacing.md), keep **Type** on **Stack**, set **Direction** to the right arrow and **Gap** to `48`, and click the middle-left cell of **Placement** so the halves align on their centers.
3. Draw a container inside it for the text, set its **Width** to `50%`, and press T to draw a heading and a paragraph in it.
4. Press I and draw an image beside the text with a **Width** of `50%` and a fixed **Height**.
5. Click the thumbnail in front of **Image URL** and choose **Fill & crop**, described in [Images, video and assets](../styling/assets.md).

![The split section selected on the desktop canvas](images/two-column-section-2.webp)

*Each half asks for 50%, so the row shrinks both to make room for the Gap.*

## Stack it on mobile

1. Click the phone icon in the bar above the page, then hold Ctrl or Cmd and click it again to show only the mobile view. The Layers tab now reads Mobile at the top.
2. Select the row and set **Direction** to the down arrow. The picture drops under the text.
3. Select the text container and set **Width** to `100%`, then do the same for the image and lower its **Height**.

![The mobile view with the section stacked and Direction set to a column](images/two-column-section-3.webp)

*Values shown in gray are inherited from desktop. Only Direction, the widths and the height are stored for mobile. See [Responsive design](../styling/responsive.md).*

## Frequently asked questions

**Should the change go on tablet or mobile?** Values cascade from desktop to tablet to mobile, so an override made on tablet applies to phones too. Put it on tablet if 800 px is already too tight for two columns, on mobile if the tablet view still looks right.

**Can I do this with a grid instead?** Yes. Set **Type** to **Grid** with two **Columns** on desktop, then change **Columns** to `1` while the mobile view is active. The [image grid recipe](image-grid.md) uses that approach.

**How do I put the picture first on mobile only?** Select the image while the mobile view is active and set **Order** under **Layout** to `-1`. Order moves a child among its siblings without touching the tree.

**Why did my desktop layout change too?** Check the label at the top of the Layers tab before editing. If it says Desktop, the edit went to the base that every breakpoint inherits. Undo, switch views and try again.
