---
title: "External editor"
slug: "external-editor"
sidebar_position: 6
description: "Edit scripts in VS Code or a fork through the Frappe Script Editor extension."
---

Learn how to open a site's [page scripts](page-scripts.md), styles, [data scripts](../dynamic-content/data-script.md) and head and body HTML in VS Code with the Frappe Script Editor extension, edit them there, and sync each save back to the site.

## Install the extension

1. In VS Code, open the Extensions view and install **Frappe Script Editor**, published at [marketplace.visualstudio.com](https://marketplace.visualstudio.com/items?itemName=PratikBadhe.frappe-script-editor). Forks that use the same marketplace work too.
2. Its source and build steps are at [github.com/frappe/frappe-script-editor](https://github.com/frappe/frappe-script-editor).

## Create API keys

1. Open your own user record in the desk at `/app/user/<your email>` and switch to the **Settings** tab.
2. Expand **API Access** and click **Generate Keys**.
3. Copy the API key and the API secret the desk shows you.

![The API Access section of the User form](images/external-editor-1.webp)

*The extension authenticates with these keys, so it sees exactly what your user can edit.*

## Connect the site

1. Click the Frappe icon in the Activity Bar to open the **Frappe Script Editor** sidebar.
2. Click **Add Site** and enter a name, the site's address, the **API Key** and the **API Secret**.
3. The site appears in the sidebar; a tick marks a site where Builder is installed.

## Find a script in the tree

Opening the site lists the site settings first, then the first 15 pages by name; a search entry filters them and an eye icon shows or hides pages.

- The settings entry holds `client-script.js`, `style.css`, `head-code.html` and `body-code.html`: the [global script](global-scripts.md), global style and the site's head and body HTML.
- Each page holds a `Client Scripts` folder with one `.js` or `.css` file per attached page script, then `data-script.py`, `head-code.html` and `body-code.html`.
- A `Page Blocks` folder lists every block on the page that carries a block client script, as `client-script.js` inside a folder named after the block.

## Edit and save back

1. Click a file to open it. The extension writes a copy under `frappe-scripts` in your temporary folder, so other tools on your machine can read it as well.
2. Edit and press Ctrl+S. The extension sends the field back to the site through the REST API and shows a sync message in the status bar.
3. For a block client script the extension re-reads the page first; if the blocks changed on the site since you opened the file, it asks before overwriting them.

Changes made in Builder flow the other way as well. The extension listens to the site's realtime updates and refreshes an open file when its record changes.

:::note[Start from VS Code]
The editor has no button that opens a script in VS Code. Pick the file in the extension's sidebar instead.
:::

## Frequently asked questions

**Do I need developer mode?** No. The extension only reads and writes records through the API with your keys, so it works on any site your user can edit.

**Can I create a new script from VS Code?** No. Create the script in the Code tab, then reload the site in the sidebar and it appears under the page.

**Why is a component's script missing from the tree?** The tree covers the site settings, page scripts and the blocks of each page. A block client script that belongs to a component is edited in Builder, as described in [Component scripts and scoped CSS](../components/scripts-and-css.md).

**Where are the keys stored?** In VS Code's secret storage on your machine. Remove the site from the sidebar to forget them, and regenerate the keys in the desk if you suspect they leaked.
