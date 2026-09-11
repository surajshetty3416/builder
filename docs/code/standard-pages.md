---
title: "Standard pages in your app"
slug: "standard-pages"
sidebar_position: 7
description: "Mark a page standard, export it into an app, keep it in sync, and ship pages with an app install."
---

Learn how to mark a page as standard so Builder exports it into a Frappe app's source, keep the export in step as you edit, and have the page created on every site that installs the app.

## Before you start

Exporting writes into the app's source tree, so it only happens on a site with [developer mode](developer-settings.md) on. Run `bench --site <site> set-config developer_mode 1` on your bench and restart. Without developer mode the **Standard Page** switch is hidden, unless the page is already standard, in which case it shows locked.

## Mark the page

1. Click the gear icon in the toolbar to open **Settings** and stay on **General** under **Current Page**.
2. Turn on **Standard Page**.
3. Choose the app in the **App** select that appears. The list holds the apps installed on the site.

![The Standard Page switch with the App select](images/standard-pages-1.webp)

*The Folder select disappears for a standard page; on the dashboard it lives in a folder named after the app.*

Builder confirms with a message naming the app, and exports the page at once. From then on every save of the page exports it again, and renaming the page moves the export.

## What is exported where

Everything lands under `builder_files` in the app:

| Files | What they hold |
| --- | --- |
| `builder_files/pages/<page>/<page>.json` | The page record with its draft blocks |
| `builder_files/pages/<page>/data_script.py` | The data script |
| `builder_files/client_scripts/<script>/` | A `.json` record plus `client_script.js` or `client_script.css` for each attached [page script](page-scripts.md) |
| `builder_files/components/` | Each [component](../components/overview.md) the page uses |
| `builder_files/fonts/` and `builder_files/variables/` | Fonts and [design tokens](../styling/design-tokens.md) the blocks reference |
| `public/builder_assets/` | Images and other files the blocks link to, with the links rewritten |

The export takes the draft, not the live version, so what ships is what you see on the canvas. Attached page scripts and components export again on their own saves as well, so the app stays current without touching the page.

Turning the switch off, moving the page to another app, or deleting the page removes its files from the app, along with scripts, components, fonts and tokens that no other standard page in that app still uses.

## Ship the page with the app

When the app is installed on a site, and after every migrate, Builder imports `builder_files`: components, scripts, fonts and tokens first, then the pages, into a folder named after the app on the dashboard. A record is only overwritten when the file is newer than the copy on the site, so edits made on a production site are kept until the app ships a later version.

:::caution[Commit the export]
The exported files are ordinary source files. Commit them with the app, and check the diff after a large edit, since block JSON changes are wide.
:::

## Frequently asked questions

**Why does saving fail with "Template pages can only be modified in developer mode"?** That page belongs to a shipped [template group](../getting-started/templates.md), which is a different mechanism from standard pages. Such pages are read-only without developer mode; create a page from the template instead of editing the original.

**Can a standard page be published?** Yes. Publish it as usual. The published flag is part of the exported record, so a site that installs the app gets the page in the same state.

**Can I edit a standard page on a site without developer mode?** Yes, and the change is saved on that site. It is not written back into the app, and the next install of a newer app version replaces it.
