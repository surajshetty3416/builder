---
title: "The Layers panel"
slug: "layers"
sidebar_position: 6
description: "Tree view, expand and collapse all, rename, hide, lock, and selecting containers you cannot click on the canvas."
---

This page lists everything the Layers tab does: the tree of every block on the page, how to expand and collapse it, and how to select, rename and hide blocks from it.

## Open the tab

Press Ctrl+Shift+L or click the Layers icon in the tab strip. Selecting a block on the canvas opens the tab as well, unless Code or Bob AI is open. The label at the top names the active [breakpoint](../styling/responsive.md), Desktop, Tablet or Mobile, which is the view your edits apply to.

![The Layers tab with the Services section expanded down to a text block](images/layers-1.webp)

*Component instances are purple. The root is the first row and cannot be deleted, moved or hidden.*

## Read the tree

| Row | Meaning |
| --- | --- |
| Name | The block's own name, or its tag followed by its text when it has no name. Give blocks names so the tree reads like a table of contents. |
| Chevron | Shown on any block with children. Click it to expand or collapse that block. |
| Icon | The block kind: a hash for the root, a square for a container, columns or rows for a container laid out as a row or column, a grid for a grid, a type glyph for text, an image, a film strip for video, a link, code for an [HTML block](../code/html-and-embeds.md), an aperture for an SVG, a database for a [collection](../dynamic-content/collections.md), and a dashboard for a [component instance](../components/overview.md). |
| Dimmed row | The block is hidden on the active breakpoint, or one of its parents is. |
| Blue ring | The selected block. A row also highlights when you hover its block on the canvas, and the canvas highlights the block when you hover its row. |

Selecting a block expands every parent above it. Press Left with an expanded block selected to collapse it, and Right to expand it and move to its first child; [Working on the canvas](canvas.md) lists what the other arrow keys do. **Expand All Layers** and **Collapse All Layers** are commands in the [command palette](command-palette.md), opened with Ctrl+K.

## Select

| Action | Result |
| --- | --- |
| Click a row | Selects the block and scrolls the canvas to it. |
| Shift and click | Selects every sibling between the last selected block and this one. |
| Click the empty area below the tree | Clears the selection. |
| Up or Down arrow | Selects the previous or next block in tree order. |

Because a click on the canvas selects the innermost block under the pointer, the tree is the way to reach a container that is fully covered by its children, such as a section or a grid.

## Rename

Double-click a name, type the new one and press Enter, or right-click the row and choose **Rename**. The name is shown in the tree and in [Search Block](adding-blocks.md) results.

## Hide and show

Hover a row and click the eye icon to hide the block. Hiding sets the block's display to none for the active breakpoint only, so a block hidden while Mobile is active still shows on Desktop. Hidden blocks keep their place in the tree, dimmed, and the eye reopens them. The root has no eye, and neither does a block whose parent is already hidden.

## Context menu

Right-click a row for the same menu the canvas offers, plus **Rename**. For a container this is **Copy**, **Copy Style**, **Duplicate**, **Convert to Collection**, **Wrap in Container**, **Repeat Block**, **Save as Component**, **Rename** and **Delete**. **Paste Style** appears once a style has been copied, **Reset Overrides** while Tablet or Mobile is active, **Edit HTML** on an HTML block, and the component actions on an instance. Sites in developer mode also get **Save as Block Template**.

![The context menu opened from a row in the Layers tab](images/layers-2.webp)

*Delete removes the block on Desktop and hides it on Tablet or Mobile; Shift+Delete removes it everywhere.*

## Read-only tree

While a [version](../pages-and-publishing/version-history.md) is previewed, or on a page you cannot edit, the tree still shows and selects blocks but renaming, hiding and every menu action that changes the page are disabled.
