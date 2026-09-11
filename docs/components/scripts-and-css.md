---
title: "Component scripts and scoped CSS"
slug: "scripts-and-css"
sidebar_position: 4
description: "A client script that runs per instance, reading props, and CSS scoped to the component."
---

Learn how to give a component behavior and styles of its own: a client script that runs once for every instance, reading that instance's props, and CSS that cannot leak out of the instance.

## Open the script editor

1. Right-click an instance and choose **Edit Component**.
2. Open the **Code** tab (Ctrl+Shift+K) and click **Client Script**.
3. The **Component Client Script** dialog opens on **Block JavaScript**; the two icons in its title switch to **Block CSS**.
4. Write the code and click **Save** in the dialog, then **Save Component** above the canvas.

![The Component Client Script dialog](images/scripts-and-css-1.webp)

*The dialog's Save keeps the code on the component draft; Save Component stores it.*

## What the script receives

Builder wraps the JavaScript as `async function (component_data, props)` and calls it once for each rendered instance, with `this` set to the instance's root in the DOM.

- `props` holds the instance's prop values, already typed: numbers, booleans, and parsed arrays and objects.
- `component_data` holds whatever the component's [data script](component-data.md) put under `component.component_data`, or an empty object.
- The call happens right after the instance's own markup, before [page scripts](../code/page-scripts.md) run and before `window.page_data` exists.

```javascript
const price = this.querySelector(".card-price");
price.textContent = "$" + Math.round(Number(props.price)) + " / month";
```

Give the blocks the script needs a **Class** under **Options** and find them with `this.querySelector`. Never search from `document`: the same code runs for every instance, and two instances on one page must not touch each other's blocks.

On the canvas the script runs too, in the Restricted mode set under the [developer settings](../code/developer-settings.md), and again whenever a prop or the component data changes. There `window`, `setTimeout` and `setInterval` are undefined and writing `innerHTML` throws, so set what is visible first and wire timers and listeners after, guarded with `typeof window !== "undefined"`. Return a function and the canvas calls it before the next run; the full rules are in [Client script API](../code/client-script-api.md).

## Scoped CSS

CSS written on the **Block CSS** tab is published as a style tag inside the instance's root, wrapped in `@scope { }`. Every instance carries its own copy, and a selector such as `.card-button` matches only inside that instance, never the rest of the page.

```css
.card-button {
  transition: opacity 150ms ease;
}
.card-button:hover {
  opacity: 0.85;
}
```

Keep layout, color and spacing on the blocks so they show in the properties panel; use the CSS for hover and focus states, transitions and keyframes. The canvas applies the same rules under a selector for the instance, so target classes; a rule on `:scope` shows only on the published page.

## Frequently asked questions

**Why does the script work on the live page but not on the canvas?** The canvas runs it in Restricted mode by default, where anything that reaches the editor throws. Switch the mode in the developer settings while you debug, or gate that code on `typeof window !== "undefined"`.

**Does a block inside the component get its own script?** The Code tab edits the script of the component's root, which is where the whole component's behavior belongs. Reach the blocks inside from there.

**Can the script read page data?** Not directly, and a component should not depend on one page. Pass a value in through a prop, which an instance can bind to page data, or fetch it in the component's data script.

**Why does the script run several times in the editor?** Every change to a prop, the component data or the code runs it again on every instance. Read what you need from `props` each time instead of from what the previous run left behind.
