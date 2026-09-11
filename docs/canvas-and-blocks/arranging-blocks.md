---
title: "Arranging and nesting blocks"
slug: "arranging-blocks"
sidebar_position: 3
description: "Drag to reorder, drop into a container, wrap in a container, and how flex versus grid parents change the drop rules."
---

Learn how to move blocks around a page: reorder them by dragging, drop them into another container, wrap a selection in a new container, and read the drop line when the parent is a stack or a grid.

## Reorder by dragging

1. Press on a block and drag. After a few pixels a ghost follows the pointer and the block's slot stays empty, so nothing shifts while you drag.
2. Move over its siblings. A blue line with rounded ends marks where the block will land.
3. Release to drop it, or press Esc to put it back.

![A work cover being dragged, with the drop line between two covers](images/arranging-blocks-1.webp)

*The line is vertical between blocks laid out in a row and horizontal between blocks stacked in a column. The whole drag is one undo step.*

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/canvas-and-blocks/clips/arranging-blocks-1.mp4" controls muted loop playsinline></video>

*The dragged block keeps its slot until you let go, so nothing shifts mid-drag; the blue box around the target appears only when the drop lands in a different container.*

## Drop into another container

1. Drag the block over the middle of a container to put it inside; the container gets a blue outline and the line shows the slot among its children.
2. Drag over the outer edges of a container instead to drop beside it, in its parent. This is how you reorder past a container that sits flush against its neighbors.
3. Drag over an empty container to drop inside it at the position its first child will take.

A purple line means the target is inside a [component instance](../components/overview.md). Blocks inside a component cannot be dragged, and the root cannot move. A block with an absolute or fixed [**Position**](../styling/size-and-position.md) moves freely by the pointer instead of reordering; drop rules do not apply to it.

## Wrap in a container

1. Select one block, or several siblings with Shift and click or with a marquee.
2. Right-click and choose **Wrap in Container**. A new container takes the place of the first selected block with the selection inside it, and is selected so you can set its layout right away.

![The context menu for a work cover](images/arranging-blocks-2.webp)

*Repeat Block wraps a block in a collection instead, so it repeats once per record; see [Collections](../dynamic-content/collections.md).*

## Stack versus grid parents

1. Select the parent container and, under [**Layout**](../styling/layout-and-spacing.md), switch **Type** between **Stack** and **Grid**.
2. In a stack, set **Direction** to run the children across or down; the drop line follows the direction, and wrapped rows are read row by row.
3. In a grid, set **Columns** and **Rows**. Children fill the cells in order, the drop line marks the cell a dragged block will take, and a child selected inside a grid shows no resize handles: give it a **Col Span** and **Row Span** instead.

![The Layout section of a row of work covers after switching Type to Grid](images/arranging-blocks-3.webp)

*Switching to Grid sets two columns and a 10 px gap when the container had none. Children of a stack get Grow, Shrink and Order in their own Layout section.*

## Frequently asked questions

**Why did the block snap back when I dropped it?** You released outside any container, or over a block that cannot hold children such as an image. Drop over a container, or over the gap beside a sibling.

**How do I pull a block out of a deeply nested container?** Drag it over the container it came from: when that container has no other child, the drop goes beside the container rather than back inside it. Or right-click the block, **Copy**, select the new parent and paste.

**Can I reorder from the Layers tab?** Not by dragging on this version. Use the canvas to move blocks and the Layers tab to select, rename and hide them.

**How do I duplicate a block?** Select it and press Ctrl+D, or choose **Duplicate** from the context menu. The copy is inserted right after the original.
