---
title: "Component props"
slug: "props"
sidebar_position: 3
description: "Typed props (text, number, boolean, color, image, select, object, list), per-instance values, binding a prop to a block."
---

Learn how to give a component props, bind the blocks inside it to those props, and set a different value on each instance, so one pricing card can read Starter on one page and Pro on another.

## Add a prop

1. Right-click an instance and choose **Edit Component**.
2. Open the **Code** tab (Ctrl+Shift+K). Under **Component Props**, click **Add**.
3. Enter a **Label**. The **Key** fills in from it in lowercase with underscores; this is the name scripts read.
4. Pick a **Type** and fill in the options it shows, such as **Default Value**.
5. Click **Save** in the popover, then **Save Component** above the canvas.

![The Component Props list with the Add popover open](images/props-1.webp)

*Click a prop in the list to edit it; the cross removes it.*

| Type | Options | Input on the instance |
| --- | --- | --- |
| String | **Default Value** | Text |
| Number | **Min. Value**, **Max. Value**, **Default Value** | Number |
| Boolean | **True Label**, **False Label**, **Default Value** | Toggle showing the two labels |
| Select | **Options**, **Default Value** | Dropdown of the options |
| Array | **Min. Items**, **Max. Items**, **Default Items** | A list of **Items** |
| Object | **Min. Items**, **Max. Items**, **Default Items** | Key and value **Items** |
| Image | **Default Value** | Image upload with fit |
| Color | **Default Value** | Color picker |

## Bind a block to a prop

1. Still editing the component, select the block that should follow the prop, for example the title.
2. In the properties panel, click the plus icon next to **Content** and choose **Set Dynamic Value**.
3. Pick the prop. The list shows each prop with its current value.

![Set Dynamic Value listing the component's props](images/props-2.webp)

*Page data is absent from this list while you edit a component, because a component must render on any page.*

The same plus icon sits on **Image URL**, **Link To**, **Background** and the other properties that accept a value from data, so a prop can drive an image, a link or a color. Under **Options**, **Condition** takes a boolean prop to show a block only when it is true. A [collection](../dynamic-content/collections.md) can repeat over an Array or Object prop; see [Components with their own data](component-data.md).

## Set values per instance

1. Back on the page, select an instance.
2. Open **Component Options** at the top of the properties panel. Each prop appears under its label, with the default as placeholder.
3. Enter a value. Clear it to fall back to the default.

![Component Options on a Pro instance](images/props-3.webp)

*The section appears only when the component declares at least one prop.*

Every prop also reaches the component's scripts as `props`; see [Component scripts and scoped CSS](scripts-and-css.md).

## Frequently asked questions

**Can an instance take a prop value from page data?** Yes. The plus icon next to a prop under **Component Options** offers **Set Dynamic Value** with the page's [data keys](../dynamic-content/binding-data.md), so a card on a detail page can show the record's title.

**Do blocks inside the component see props of an outer component?** Yes. Props are passed down, so an instance nested inside another component can bind to the outer one's props, and its own win when names clash.

**What happens to props when I detach an instance?** Each prop becomes a fixed value on the detached blocks, its current value or the default, and the Component Options section disappears.

**I renamed a key. Why did the bound block stop following it?** Renaming the key changes the declaration only. Blocks bound to the old key keep it, so bind them again with **Set Dynamic Value**.
