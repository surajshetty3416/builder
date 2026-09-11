---
title: "Add interactivity with a client script"
slug: "interactivity"
sidebar_position: 9
description: "Tabs, an accordion or a counter built with a page script that selects blocks by class, listens to events and toggles styles."
---

Learn how to build tabs from plain blocks and a [page script](../code/page-scripts.md) that finds them by CSS class, listens for clicks and toggles which panel shows. The same pattern gives you an accordion or a counter.

## Mark the blocks

1. Add a row container holding three button blocks labeled Monthly, Yearly and Team.
2. Select each button, open **Options** and set **Class** to `tab`; then open **HTML Attributes** and add `data-tab` with the values `monthly`, `yearly` and `team`.
3. Below the row, add three containers, one per plan, each with a heading and a paragraph.
4. Give each container the class `panel` and an HTML attribute `data-panel` with the matching value.

The [CSS class](../styling/custom-css.md) is how the script finds the blocks and the HTML attribute is how it pairs a button with a panel. Neither changes how the blocks look.

## Write the script and the style

1. Open **Code** (Ctrl+Shift+K), click **Client Script**, then **New Script** and **JavaScript**, and paste:

```javascript
const tabs = document.querySelectorAll(".tab");
const panels = document.querySelectorAll(".panel");

function show(name) {
  tabs.forEach((tab) => tab.classList.toggle("is-active", tab.dataset.tab === name));
  panels.forEach((panel) => (panel.hidden = panel.dataset.panel !== name));
}

tabs.forEach((tab) => tab.addEventListener("click", () => show(tab.dataset.tab)));
show(tabs[0].dataset.tab);
```

2. Click **New Script** again, choose **CSS**, and paste:

```css
.panel[hidden] {
  display: none;
}
.tab {
  border-bottom: 2px solid transparent;
}
.tab.is-active {
  border-bottom-color: #171717;
}
```

3. Click **Save**, then **Publish**.

![The client script dialog with the tabs script](images/interactivity-1.webp)

*The list on the left is the load order. The style loads in the head and the script after the blocks.*

The first rule matters. Every block ships with its own `display` value, `flex` for a container, and that rule outranks the browser's default for `hidden`; without it the panels stay visible whatever the script sets.

## Check the result

1. Open the live page. Only the first panel shows, and its button carries the underline.
2. Click the Yearly button. The panel swaps and the underline moves.

![The published page with the Yearly tab active](images/interactivity-2.webp)

*The script runs before `window.page_data` exists, which is fine here; a script that needs page data should wait for DOMContentLoaded.*

## Frequently asked questions

**Why do all three panels show on the canvas?** Page scripts and page styles do not run there. Use the play icon in the toolbar to open the preview, or the live page.

**How do I make an accordion instead?** Keep the classes, put each button above its panel, and in the click handler toggle only that pair: `panel.hidden = !panel.hidden`.

**And a counter?** One button, one text block with a class, and a handler that increments a number and writes it with `textContent`. Nothing about the page changes.

**Can a block react to another block's script?** Yes. `events.dispatch("plan:changed", name)` in one script and `events.listen("plan:changed", callback)` in another use the helpers every page carries. See [Client script API](../code/client-script-api.md).
