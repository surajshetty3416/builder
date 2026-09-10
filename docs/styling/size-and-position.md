---
title: "Size and position"
slug: "size-and-position"
sidebar_position: 5
description: "Width and height, min and max, aspect ratio, position modes, offsets, z-index, sticky headers."
---

Learn how to size a block with fixed, relative and content-driven values, keep it within limits, take it out of the normal flow, and make a navbar stick to the top of the window.

## Set width and height

1. Select the block and open **Dimension**.
2. Type a **Width** or **Height** in px, %, vw or vh, or pick **Auto**, **Fit Content** or **Stretch** from the list.
3. Drag the label up or down to scrub the number while you watch the canvas.

![The Dimension section of the Fronds hero image](images/size-and-position-1.webp)

*Stretch is 100 % of the parent. Height stays Auto on most blocks, so the content decides.*

## Limit the size

1. Set **Max Width** on a container that should not grow past a reading width, for example `1200px`, and keep **Width** at **Stretch** so it shrinks on narrow windows.
2. Set **Min Height** on a section that must keep some presence even with little content.
3. Use **Min Width** and **Max Height** the same way. A limit wins over the width or height it bounds.

## Keep an aspect ratio

1. Leave **Height** at **Auto**.
2. Open **More Styles**, click **Add CSS property**, type `aspect-ratio` and set a value such as `16 / 9`.
3. Set the image's fit to **Fill & crop** under **Image Options** so the picture fills the box. See [Custom CSS and attributes](custom-css.md) for the section.

## Position a block

1. Open **Position** and pick a mode. **Auto** keeps the block in the normal flow. **Relative** nudges it from its own spot without moving its neighbors. **Free** places it against its parent, out of the flow. **Fixed** pins it to the window. **Sticky** keeps it in the flow until it reaches an offset, then holds it there while the page scrolls.
2. Type the offsets, **Top**, **Right**, **Bottom** and **Left**, in px or %.
3. Set **Z-Index** in **Style**, which appears once the block is positioned, to decide which positioned block sits on top.

Choosing any mode other than **Auto** also sets the parent to **Relative**, so the offsets measure from the parent rather than from the page. Going back to **Auto** clears the offsets.

## Make a sticky navbar

1. Select the navbar container in the Layers tab.
2. In **Position**, choose **Sticky** and set **Top** to `0`.
3. Give it a **Z-Index** of `10` or more in **Style**, and a **Background**, so the content scrolling under it stays hidden.

![The Position section of a sticky navbar](images/size-and-position-2.webp)

*A sticky block only sticks inside its parent. If the parent ends, so does the effect.*

## Frequently asked questions

**Why does my sticky navbar scroll away?** A container between the navbar and the page clips overflow. Setting a **Radius** switches **Overflow X** and **Overflow Y** to **Hidden**, and a hidden overflow on any ancestor cancels sticky. Set them back to **Visible**.

**Why did the canvas show a Free block in the wrong place?** Its offsets are measured from the nearest positioned ancestor. Builder sets the parent to **Relative** when you pick **Free**, but a parent moved later may need it again.

**Can two blocks overlap?** Yes. Give the top one **Free** or **Relative** and a higher **Z-Index**.

**Where is the height of a grid row?** In the parent's **Layout** section, under **Rows** and **Row Height**. See [Layout and spacing](layout-and-spacing.md).
