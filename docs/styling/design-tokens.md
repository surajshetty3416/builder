---
title: "Design tokens"
slug: "design-tokens"
sidebar_position: 9
description: "Color, font and dimension tokens with light and dark values, the token manager, and retheming a site by editing tokens."
---

Learn how to define the colors, fonts and dimensions of a site once as design tokens, use them in any block, and retheme the whole site by editing them.

## Open the token manager

1. Press Ctrl+Shift+V, or click the **Design Tokens** icon in the tab strip.
2. Switch between **Colors**, **Fonts** and **Dimensions**; each tab shows how many tokens it holds.
3. Type in **Search tokens** to filter by name or group.

![The Design Tokens popup filtered to the Lull palette](images/design-tokens-1.webp)

*Tokens are listed under their group; ungrouped tokens come first. A token that ships with an app is marked read-only.*

## Create a token

1. Click **Add Token**. A new row opens at the top of the list.
2. Type a name such as `accent`, then a light value by picking a color or typing a hex, and a dark value in the third cell. Press Enter.
3. For a font, pick the family from the list; for a dimension, type a length such as `24px`.

Or start from a color you already like: type it into any color field, open the field's list and click **Save as Token**.

![The New Token dialog opened from a color field](images/design-tokens-3.webp)

*A token created this way gets the color as its light value; add the dark value in the token manager.*

## Use a token

1. Click into any color field, such as **Background** or **Text Color**, and type part of a token's name. Pick it from the list, which shows each token's color.
2. For fonts, open **Family** and choose a token under **Design tokens**.
3. For dimensions, hover the token's row in the manager and click the copy icon. Paste the copied `var(--…)` handle into any field: **Padding**, **Gap**, **Width** or a row in [**More Styles**](custom-css.md).

![The color token list in a Text Color field](images/design-tokens-2.webp)

*A field holding a token shows the name in violet. Clearing it with the x drops the token, not the value it points to.*

## Edit and organize

Double-click a cell to edit it in place; Tab moves to the next cell. Right-click a token for **Move to Group** and **Remove from Group**; a group is any name you type, and the list sorts groups alphabetically. Select several rows to delete or move them together. **Upload CSV** creates or updates many tokens at once, and **Download sample** gives you the columns.

## Retheme the site

1. Change a token's value in the manager.
2. Watch the canvas: every block that references the token updates, on every page.
3. Publish nothing. Live pages read the tokens from a shared stylesheet, so they pick up the new value on their next load.

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/styling/clips/design-tokens-1.mp4" controls muted loop playsinline></video>

*Tab commits the light value and moves straight to the dark cell. Ctrl+Shift+D switches the canvas to dark mode without reaching for the moon icon.*

## Frequently asked questions

**Where are tokens stored?** On the site, not on a page. Every page and component of the site shares one set.

**Do tokens survive copying blocks to another site?** Yes. Copied blocks carry the tokens they use and paste them along with the blocks; [Paste designs, images and SVG from the clipboard](../recipes/paste-from-clipboard.md) explains how they are matched.

**What is the value behind the name?** A `var()` handle named after the token's id. That is what the copy icon gives you, and what a published page writes into its stylesheet with both the light and the dark value.

**Can I rename a token?** Yes, double-click its name. Blocks reference the id, not the name, so nothing breaks.
