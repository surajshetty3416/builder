---
title: "Layout and spacing"
slug: "layout-and-spacing"
sidebar_position: 2
description: "Flex and grid, direction, wrap, alignment, gap, padding and margin, with the spacing handles on the canvas."
---

Learn how to lay out a container as a stack or a grid, align and space its children, and set padding and margin from the panel or straight on the canvas.

## Choose a layout type

1. Select a container, on the canvas or in the [Layers](../canvas-and-blocks/layers.md) tab.
2. In **Layout**, set **Type** to **Stack** to line the children up in one direction, or **Grid** for rows and columns.
3. For a stack, pick a **Direction**: the right arrow places children side by side, the down arrow one under the other.

![The Layout section of the Lull hero buttons](images/layout-and-spacing-1.webp)

*Switching to Grid starts you with two columns and a 10 px gap, and clears a fixed height on a container that has children so the rows can grow.*

## Align and distribute a stack

1. Click a cell of the **Placement** grid to pin the children to a corner, an edge or the center.
2. Set **Distribution** to **Space Between**, **Space Around** or **Space Evenly** to spread them over the free space instead.
3. Type a **Gap**, or click **Set separately** to give the vertical and horizontal gaps different values.
4. Set **Wrap** to **Wrap** so children flow onto a new line when the container runs out of room.

Select a child of a stack and its own **Layout** section shows **Grow**, whether it takes the free space, **Shrink**, whether it may get narrower than its content, and **Order**, which moves it among its siblings without touching the tree.

## Set up a grid

1. Set **Grid Type** to **Fixed** and type the number of **Columns** and **Rows**.
2. Or choose **Auto** and set an **Item Width**: Builder fits as many columns of that width as the row allows, so the grid reflows on its own.
3. Select a child and set **Col Span** or **Row Span** to let it cover more than one cell.

![The Layout section of the Lull plans grid](images/layout-and-spacing-2.webp)

*Three fixed columns with a 20 px gap. Rows are left unset, so the grid adds them as cards arrive.*

## Padding and margin

1. Open **Spacing**. **Padding** is the space inside the block's edge, **Margin** the space it keeps from its neighbors.
2. Type one value to apply it to all four sides, in px, em or rem.
3. Click **Set separately** to get a field per side, T, R, B and L, and **Use for all** to merge them again.

![The Spacing section with Padding split per side](images/layout-and-spacing-3.webp)

*The root has no Margin row, since nothing surrounds it. Sides that already differ open in split mode by themselves.*

## Drag spacing on the canvas

A selected container shows small handles just inside each edge for padding and just outside for margin. Drag one to change that side; the panel follows and the value lands on the active breakpoint, like any other change. Text blocks have no handles, so set their spacing in the panel.

## Frequently asked questions

**Why is Layout missing for my block?** Images, videos, inputs and HTML blocks have no children to lay out, so the section is hidden. For a text block, only the child properties of its parent's layout appear.

**How do I center one block?** Select its parent, set **Direction** to the down arrow and click the middle cell of **Placement**. To center a block of fixed width by itself, set its **Margin** left and right to `auto`.

**How do I make a two-column section stack on mobile?** Make Mobile the active breakpoint, select the container and change **Direction** to the down arrow, or **Columns** to `1`. See [Responsive design](responsive.md), or follow [Build a two-column section that stacks on mobile](../recipes/two-column-section.md).

