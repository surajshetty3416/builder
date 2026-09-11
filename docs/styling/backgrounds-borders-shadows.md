---
title: "Backgrounds, borders and shadows"
slug: "backgrounds-borders-shadows"
sidebar_position: 4
description: "Fills, gradients, images as backgrounds, border, radius, shadow, opacity, overflow."
---

Learn how to fill a block with a color, gradient or image, give it a border and rounded corners, add one or more shadows, and control its opacity and overflow, all from the **Style** section.

## Set a background

1. Select the block and open **Style**.
2. Type into **Background**: a hex color, the name of a [color token](design-tokens.md) from the list, or an image address. Or click the color square in front of the field to open the picker.
3. Use the picker's three tabs: a color tab with a spectrum and recently used colors, an image tab, and a gradient tab with **Linear** and **Radial** gradients built from color stops.

![The background picker on a Fronds feature card](images/backgrounds-borders-shadows-2.webp)

*A text block gets an extra Clip Background to Text switch, which paints the letters with the fill instead of the box.*

## Place a background image

1. On the image tab, click **Upload**, or **Replace** once an image is set, and pick a file. The image fills the block, centered and not repeated.
2. Switch between **Fill & crop**, **Fit** and **Auto**. With **Fill & crop**, drag the dot on the preview to choose the focal point that always stays visible.
3. With **Fit** or **Auto**, pick a repeat mode from the four icons. The trash icon clears the image and its settings.

You can also hold Shift and drop an image file from your computer onto a container to make it the background. For an image hosted elsewhere, the **Serve Locally** button under **Background** copies it to your site as WebP; see [Assets](assets.md).

## Borders and corners

1. Pick a **Border Color**. Builder adds a 1 px solid border and shows **Border Width** and **Border Style**.
2. Type one width for all sides, or click **Set separately** for a field per side. Choose **Solid**, **Dashed** or **Dotted**.
3. Set a **Radius**, again for all corners or separately for TL, TR, BR and BL. Setting a radius also turns **Overflow X** and **Overflow Y** to **Hidden**, so children are clipped to the rounded corners.

![The Style section of a feature card](images/backgrounds-borders-shadows-1.webp)

*Both the fill and the border color are tokens, so the card follows the site's dark values on its own. Clearing Border Color removes width and style with it.*

## Add shadows

1. Click the square in **Shadow** to open the editor and pick **Small**, **Medium** or **Large**.
2. Click **+ Add Shadow Layer** to stack another shadow, each with X and Y offsets, blur, spread, a color and an outset or inset toggle.
3. Drag inside the small square next to the fields to move the offset by hand, and watch the preview at the top.

![The shadow editor](images/backgrounds-borders-shadows-3.webp)

*The field accepts a full box-shadow value too, pasted from anywhere.*

## Opacity, overflow, cursor and rotation

**Opacity** fades the whole block, children included. **Overflow X** and **Overflow Y** decide what happens to content larger than the block: **Auto** scrolls when needed, **Hidden** clips, **Scroll** always shows scrollbars. **Cursor** sets the pointer a visitor sees, **Rotation** turns the block in degrees, and **Z-Index** appears once the block is positioned; see [Size and position](size-and-position.md).

## Frequently asked questions

**Can I change the background on hover?** Yes. Click the plus icon in front of **Background**, choose **On Hover** and set the hover fill in the new row. See [Hover, focus and transitions](states-and-transitions.md).

**What happens to a background in dark mode?** A token switches to its dark value, a fixed color stays as it is, and a background image is not dimmed. See [Light and dark mode](dark-mode.md).

**Why did my rounded corners cut off a dropdown?** Setting a radius switches overflow to hidden. Set **Overflow X** and **Overflow Y** back to **Visible** on that block.
