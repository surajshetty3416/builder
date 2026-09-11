---
title: "Custom CSS and attributes"
slug: "custom-css"
sidebar_position: 11
description: "More styles, custom CSS properties, class names, custom attributes, accessibility attributes."
---

Learn how to reach CSS the panel has no control for, name blocks with CSS classes and HTML attributes, set accessibility attributes, and attach a stylesheet to one page or to the whole site.

## Add a CSS property to a block

1. Select the block and open **More Styles** at the bottom of the panel.
2. Click **Add CSS property** and type the property's name, for example `aspect-ratio` or `mix-blend-mode`. Any valid property that has no control of its own is accepted.
3. Set the value in the row that appears. It behaves like every other property: states through the plus icon, breakpoints through the active view, and the x to clear.

![More Styles holding two properties](images/custom-css-1.webp)

*Right-click a row and choose Remove to drop the property. A block that already carries such a property opens the section by itself.*

## Name a block

1. Open **Options** and type one or more names into **Class**, separated by commas.
2. Refer to them from a stylesheet or a [client script](../code/page-scripts.md). Builder styles the block through a class of its own, so yours stays free for your rules.

## Set attributes

1. Open **HTML Attributes**, type a name and a value, and click **Add**. Use it for `data-` attributes, `id` or anything a script or an embed needs. A value can also be bound to [page data](../dynamic-content/binding-data.md).
2. Open **Accessibility** to change the block's **Tag**, for example to `nav`, `section` or `header`, and to set **Aria Label**, **Role** and **Tab Index**.

![Options, Accessibility and HTML Attributes on a button](images/custom-css-2.webp)

*Link, Alt Text and Image URL are attributes too, but they have their own fields.*

## Write a page stylesheet

1. Press Ctrl+Shift+K to open **Code** and click **Client Script**.
2. Click **New Script** and choose **CSS**. Write rules against the classes you set above.
3. Drag the entries to change their order, or use **Attach Script** to reuse a stylesheet from another page.

The rules apply in the preview and on the published page, not on the canvas. See [Page scripts and styles](../code/page-scripts.md).

## Style the whole site

Open **Settings**, then **Code** under Global, and write into **Style**. It loads on every page of the site. For CSS that belongs to one component, use the component's own **CSS** tab; see [Component scripts and CSS](../components/scripts-and-css.md).

## Frequently asked questions

**When should I use More Styles instead of a stylesheet?** When the value belongs to this block. It stays visible in the panel, follows breakpoints and states, and is copied with the block. Use a stylesheet for rules that span many blocks or need selectors.

**Why does my rule not win?** The panel writes each block's styles into its own class in the page head, before your stylesheet. Give your selector the same or higher specificity, or set the value in **More Styles**.

**Can I set a property the panel already has a control for?** Not through **More Styles**: those properties are hidden from its list so there is one place to edit them. Use the control.

**Does a CSS class change the layout?** No. Builder attaches no styles to the names you type; they only exist for your own CSS and scripts. [Add interactivity with a client script](../recipes/interactivity.md) uses them to find blocks.
