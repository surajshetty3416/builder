---
title: "Page scripts and styles"
slug: "page-scripts"
sidebar_position: 2
description: "The Code panel, page-level JavaScript and CSS, ordering, and the public URLs they publish to."
---

Learn how to attach JavaScript and CSS to a page from the Code tab, reuse one script on several pages, and write a block client script for a component.

## Open the Code tab

1. Open the page in the editor and click **Code** in the left panel, or press Ctrl+Shift+K.
2. Click **Client Script** to open the client script dialog. **Data Script** next to it opens the Python editor covered in [Data scripts](../dynamic-content/data-script.md).

![The Code tab with its two buttons and the Page Data Preview](images/page-scripts-1.webp)

*The Page Data Preview below the buttons shows what the data script returned for this page.*

## Add a page script or page style

1. Click **New Script** and choose **JavaScript** or **CSS**. Builder creates the script, attaches it to the page and opens it.
2. Write your code in the editor and click **Save**.
3. Click the dots next to a script's name to **Rename** it or to **Remove Script**, and drag the handle in front of a name to change the order.

![The client script dialog with a JavaScript entry selected](images/page-scripts-2.webp)

*Each entry is a record of its own; the link next to its name lists the pages it is attached to.*

On save, Builder minifies JavaScript, compresses CSS, and writes the result to a file under `/files/page_scripts` or `/files/page_styles` with a new version query, so visitors never see a stale copy. The list order is the load order.

Page scripts and styles run on the preview screen and on the published page, not on the canvas, so click the play icon in the toolbar to see them work.

## Reuse a script on another page

1. Open the other page, open **Code** and click **Client Script**.
2. Click **Attach Script** and pick the script; the list shows every script on the site as `name.js` or `name.css`.
3. Edit the shared script from either page; a change reaches every page it is attached to.

**Remove Script** only detaches the script from the current page; the record and its file stay, so other pages keep working.

## Write a block client script

A block client script belongs to a component or a block template, so you write it while editing the component.

1. Right-click an instance and choose **Edit Component**, or double-click the component in the **Components** tab.
2. Open **Code** and click **Client Script**. The dialog now shows **Block JavaScript**, with a **Block CSS** pane behind the tabs in its title.
3. Write the JavaScript with `this` as the block's element, click **Save**, then click **Save Component** in the toolbar.

![The client script dialog while editing a component, showing Block JavaScript](images/page-scripts-3.webp)

*Block CSS is scoped to the block on the published page, so a plain `.year` selector cannot leak into the rest of the page.*

On the canvas the script runs inside a sandbox whose strictness the [developer settings](developer-settings.md) choose. See [Client script API](client-script-api.md) for what `this`, `component_data`, `props` and `events` hold.

## Frequently asked questions

**Why does nothing happen on the canvas?** Page scripts only run on the preview screen and on the published page. Open the preview to try them.

**Where is the file that visitors load?** Under `/files/page_scripts` or `/files/page_styles`, with a name built from the script's name and a random suffix. The `Builder Client Script` record's **Public URL** field holds the exact address.

**Can I load a library from a CDN?** Yes, but not from the Code tab. Put the `<script src>` tag in the page's or the site's head or body HTML, described in [Global scripts and styles](global-scripts.md), and it loads before the page scripts.
