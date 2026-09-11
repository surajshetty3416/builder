---
title: "How the properties panel works"
slug: "properties-panel"
sidebar_position: 1
description: "Sections, the property search, breakpoint overrides, state overrides, inherited values, and what a reset does."
---

After this page you will be able to name every part of the properties panel and predict where a value you type ends up: on which block, at which breakpoint, in which state, and what clears it again.

## Sections

The panel on the editor's right fills as soon as you select a block; with nothing selected it reads **Select a block to edit properties**. It is one column of sections, each with a title you click to collapse it. Which sections appear depends on the block. A button starts with **Link**, an image with **Image Options**, a video with **Video Options**. **Layout** is skipped for images, videos, inputs and HTML blocks, and **Typography** appears for text, containers and inputs. **Style**, **Dimension**, **Spacing**, **Options**, **Accessibility** and **HTML Attributes** are there for every block, and **Data Key** for every block except a collection. **Transition**, **Position**, **Accessibility**, **HTML Attributes** and **More Styles** start collapsed until they hold a value. The [Property reference](property-reference.md) lists every section, its properties and the CSS each one writes.

![The properties panel with a button selected](images/properties-panel-1.webp)

*A button: Link first, then Layout with only the properties a child of a stack needs, then Typography.*

## Search

The box at the top filters the whole panel. Type part of a property's name or a related word, `radius`, `bg` and `flex` all work, and only the matching rows stay, with their sections opened. Clear the box to get the full panel back.

![The panel filtered to "border"](images/properties-panel-3.webp)

*Border Width and Border Style stay hidden until the block has a border color.*

## Values and placeholders

A property shows the value stored on this block for the active breakpoint in dark text. Gray text is a placeholder: the value the block gets anyway, inherited from a wider breakpoint, taken from the [component](../components/overview.md) an instance is based on, or the browser default shown as unset. Typing over a placeholder stores a value. The x at the end of a field removes the stored value again and the placeholder returns; that is all a reset is. Drag a numeric label up or down to change its number, or press the arrow keys inside the field.

## Breakpoints

Every block keeps three sets of values: desktop, tablet and mobile. The panel edits the set of the active breakpoint, the view you last clicked in, named at the top of the [Layers](../canvas-and-blocks/layers.md) tab. Values cascade downward: a mobile value falls back to the tablet value, which falls back to desktop. A desktop change therefore reaches every view unless a narrower one overrides it, and a mobile change never touches desktop. Right-click a block and choose **Reset Overrides** to drop every tablet or mobile value at once. See [Responsive design](responsive.md).

## States

The plus icon in front of a label opens a menu with **On Hover**, **On Active** and **On Focus**. Picking one adds a second row under the property, holding the current value and ready to be changed for that state alone. Hover the row and click the x to remove it. The same menu offers **Set Dynamic Value** where a property can be bound to [page data](../dynamic-content/binding-data.md), and **Dark Mode** on an image's **Image URL**. See [Hover, focus and transitions](states-and-transitions.md).

![The menu behind the plus icon](images/properties-panel-2.webp)

*Only the states the property does not have yet are listed.*

## Design tokens in pickers

Every color field is a picker and a search box at once: type to filter the site's color tokens, pick one, and the field shows the token's name in violet instead of a hex value. **Family** lists font tokens first, then uploaded fonts, then the default catalog. A token keeps the block tied to the site's palette, so editing the token later restyles the block. See [Design tokens](design-tokens.md).

## Where to go next

Start with [Layout and spacing](layout-and-spacing.md) to arrange a section, then [Typography](typography.md) and [Backgrounds, borders and shadows](backgrounds-borders-shadows.md) for its look, with the [Property reference](property-reference.md) open for the exact options of any control.
