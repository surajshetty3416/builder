---
title: "Working on the canvas"
slug: "canvas"
sidebar_position: 1
description: "Select, marquee select, pan, zoom, snap guides, breakpoint switching, and the canvas dark-mode toggle."
---

Learn how to select blocks, move around a page and check it at every breakpoint on the canvas.

## Select blocks

1. Click a block to select it. The [Layers](layers.md) tab opens on it and the properties panel shows its sections.
2. Hold Shift and click another block in the same container to select every block between them.
3. Press an arrow key to walk the tree in Layers order: Up and Down for the previous and next block, Right to expand a block and select its first child, and Left to collapse an expanded block or else select the previous block, or the parent when there is none.
4. Click the gray area beside the page to clear the selection.

![The face of the Volt Mobility cover selected on the canvas, with corner handles and its padding shaded](images/canvas-1.webp)

*A container or image gets four corner handles plus padding and margin handles; a text block gets one corner handle, which changes its font size.*

## Select with a marquee

1. Press on the gray area beside the page and drag a rectangle over the blocks you want.
2. Let go. Blocks fully inside the rectangle are selected, and so is any block more than half covered.
3. Hold Shift while dragging to add to the current selection instead of replacing it.

![A marquee drawn over the Selected work section](images/canvas-2.webp)

*The marquee picks the outermost blocks it covers: when a container is fully inside, you get the container, not its children.*

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/canvas-and-blocks/clips/canvas-1.mp4" controls muted loop playsinline></video>

*A press on the gray area only becomes a marquee once the pointer moves 5 px, so a plain click there still clears the selection.*

## Pan and zoom

Scroll to pan, and hold Ctrl or Cmd while scrolling to zoom toward the pointer. Hold Space, or press H, and drag to pan by hand. Ctrl+= and Ctrl+- zoom in steps of 10 percent, Ctrl+0 returns to 100 percent, and Ctrl+Shift+0 fits the page to the window, like the icon in the zoom pill. Zoom runs from 10 to 1000 percent.

While you drag a resize handle, a pink guide appears when the edge lines up with an edge, quarter or center line of the parent or the page, and the edge snaps to it.

## Switch breakpoints

1. Click the tablet or phone icon in the bar above the page to show that view next to the desktop one; click again to hide it.
2. Hold Ctrl or Cmd and click an icon to show only that view.
3. Click a view's label, or any block inside it, to make it the active breakpoint. The Layers tab names the active one at the top.
4. Change a property while Tablet or Mobile is active and it applies to that breakpoint only; [Responsive design](../styling/responsive.md) covers overrides and how to take them back.

![Desktop and Mobile views side by side](images/canvas-3.webp)

*Desktop renders the page 1400 px wide, Tablet 800 px and Mobile 420 px. At least one view always stays visible.*

## Preview dark mode

Click the moon icon at the left of the breakpoint bar, or press Ctrl+Shift+D, to see the page with the dark values of its [design tokens](../styling/design-tokens.md) and images; the sun icon goes back. Giving them those values is covered in [Light and dark mode](../styling/dark-mode.md).

![The Denim page on the canvas in dark mode](images/canvas-4.webp)

*Images without a dark-mode file are dimmed slightly, exactly as the published page dims them.*

## Frequently asked questions

**Why does my click select a block inside the one I want?** A click selects the innermost block under the pointer. Pick the container in the Layers tab, or press Left until you reach it: Left steps back through the earlier blocks, then climbs to the parent.

**Where did the page go after I zoomed?** Press Ctrl+Shift+0 to fit the page to the window.

**Why does Delete only hide my block on mobile?** While Tablet or Mobile is active, Delete hides the block for that breakpoint so the desktop layout stays intact. Hold Shift and press Delete to remove it everywhere.

