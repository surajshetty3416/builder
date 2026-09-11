---
title: "Responsive design"
slug: "responsive"
sidebar_position: 7
description: "Desktop, tablet and mobile breakpoints, per-breakpoint overrides, hiding blocks per breakpoint, testing each view."
---

Learn how to check a page at the tablet and mobile breakpoints, change a property for one breakpoint only, hide a block on small screens, and take those changes back.

## Show the other breakpoints

Click the tablet or phone icon in the small bar above the page to show that view next to the desktop one, at 800 or 420 px wide, then click a block inside a view, or the view's label, to make it the active breakpoint; the [Layers](../canvas-and-blocks/layers.md) tab names the active one at the top. [Working on the canvas](../canvas-and-blocks/canvas.md) covers the rest of the bar.

![The breakpoint bar with Tablet shown](images/responsive-2.webp)

*The moon icon on the left previews dark mode; the three icons switch views on and off, and one always stays visible.*

![Desktop and Tablet side by side](images/responsive-1.webp)

*Lull already reflows: its headline drops from 96 to 72 px on tablet.*

## Override a property for one breakpoint

1. Make Tablet or Mobile the active breakpoint.
2. Change a property in the properties panel, for example **Size** under **Typography**. Values you have not touched stay gray, showing what the view inherits.
3. Switch back to Desktop. Its values are untouched, because a change made on a narrower breakpoint never travels up.

![The Typography section while Mobile is active](images/responsive-3.webp)

*Only Size is stored for mobile; Family, Weight and the rest fall back to desktop.*

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/styling/clips/responsive-1.mp4" controls muted loop playsinline></video>

*Left arrow climbs from the first button to its row: it selects the previous block, or the parent when there is no previous one.*

Values cascade from desktop to tablet to mobile. A tablet override therefore applies to mobile too, until mobile sets its own value. Set the desktop design first, then narrow; [Build a responsive image grid](../recipes/image-grid.md) does exactly that with a column count.

## Hide a block on one breakpoint

1. Make Tablet or Mobile active and select the block.
2. Press Delete, or hover the block's row in the Layers tab and click the eye icon. The block is hidden for that breakpoint only and its row dims.
3. Click the eye again to show it. Hold Shift and press Delete to remove a block from every breakpoint.

## Take an override back

Click the x in a field to remove that one value for the active breakpoint; the inherited value returns as a placeholder. To clear every tablet or mobile value of a block, right-click it while that breakpoint is active and choose **Reset Overrides**.

## Frequently asked questions

**At which widths do the overrides apply on the published page?** Tablet values apply to any window up to 1023 px wide, mobile values up to 576 px. The canvas draws the views at 800 and 420 px, which sit inside those ranges.

**Can I design mobile first?** No. Desktop is the base every other breakpoint inherits from, so a value set on mobile stays on mobile.

**Why does the desktop view not change when I edit?** Check the label at the top of the Layers tab. If it says Tablet or Mobile, that is where your edits go; click inside the desktop view to switch.

**Do components follow the breakpoints?** Yes. A [component](../components/overview.md) carries its own tablet and mobile values, and an instance can override them the same way.
