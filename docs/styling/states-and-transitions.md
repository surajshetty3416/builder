---
title: "Hover, focus and transitions"
slug: "states-and-transitions"
sidebar_position: 6
description: "Style a block per interaction state without CSS, and animate the change with the Transition section."
---

Learn how to style a block for the moment a visitor hovers, presses or focuses it, without writing CSS, and how to animate that change with the **Transition** section.

## Add a hover style

1. Select the block and find the property to change, for example **Background** or **Opacity** in **Style**.
2. Click the plus icon in front of the label and choose **On Hover**.
3. Change the value in the new **On Hover** row that appears under the property. The base row keeps the resting value.

![The menu behind the plus icon of Background](images/states-and-transitions-2.webp)

*Set Dynamic Value appears only on properties that can be bound to page data.*

![Background and Text Color with their On Hover rows on the Denim SHOP ALL button](images/states-and-transitions-1.webp)

*The first state you add also gives the block a Normal, Smooth transition on all properties, so the change fades instead of jumping.*

## Style active and focus

**On Active** applies while the pointer is pressed, which suits buttons and cards. **On Focus** applies while the block has keyboard focus, which matters for inputs and links reached with Tab. Both are added and removed the same way as hover. A few controls have no states because they would make no sense there: the layout **Type**, **Placement**, **Position** and the transition settings.

## Remove a state

1. Hover the state row. The dot in front of its label turns into an x.
2. Click the x. The row disappears and the base value applies in that state again.

## Tune the transition

1. Open **Transition**, which starts collapsed.
2. Set **Speed** to **Fast**, **Normal**, **Slow** or **Very Slow** (150, 300, 500 or 1000 ms), or **None** to switch the animation off.
3. Pick a **Timing** curve: **Smooth**, **Linear**, **Ease In**, **Ease Out** or **Ease In Out**.
4. Narrow **Properties** to **Transform Only**, **Opacity Only**, **Background Only** or **Colors Only** when animating everything looks busy.

![The Transition section](images/states-and-transitions-3.webp)

*Timing and Properties are hidden while Speed is None; setting Speed brings them back with Smooth and All Properties.*

## Frequently asked questions

**Can a state differ per breakpoint?** Yes. State rows follow the active breakpoint like any other value, so a hover set while Mobile is active applies to mobile only.

**Where do I see the hover?** Open the preview. The canvas shows the resting values so you can keep selecting and editing without triggering them.

**What does Builder publish?** A `:hover`, `:active` or `:focus` rule per property on the block's generated class, wrapped in the same media query as the breakpoint it was set on, plus the transition properties on the block itself.

**Can I animate a block on scroll or on load?** Not from the panel. Add a client script for that; see [Page scripts and styles](../code/page-scripts.md).
