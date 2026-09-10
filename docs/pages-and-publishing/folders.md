---
title: "Organize pages with folders"
slug: "folders"
sidebar_position: 2
description: "Create folders, move pages, and what a standard folder means."
---

Learn how to group pages into folders on the dashboard, move pages between them, and recognize the folder Builder creates on its own for standard pages. Folders only organize the dashboard; they never change a page's route.

## Create a folder

1. Open the dashboard at `/builder` and click the plus icon next to **Folders** in the sidebar.
2. Type a **Folder Name** in the **Create New Folder** dialog and click **Create Folder**.
3. Click the new folder in the sidebar. The heading changes to its name and the list shows only its pages, which is none so far.

![The Create New Folder dialog](images/folders-2.webp)

*Folder names must be unique across the site.*

## Put pages in a folder

There are three ways in, and all three leave the route untouched:

1. Open the folder first, then click **New**. Pages created from the template picker land in the folder that is open.
2. Press and hold a card on the dashboard, add more with Ctrl or Cmd, then click **Move To Folder** and pick the target in **Select Folder**.
3. In the editor, open **Settings**, and under **General** choose a **Folder** for the current page.

![Two selected pages and the Select Folder dialog](images/folders-3.webp)

*Choosing Home in Select Folder takes the pages out of every folder.*

A page belongs to one folder at a time. **All Pages** always lists everything, folder or not.

## Rename or delete a folder

![The dashboard filtered to one folder](images/folders-1.webp)

*The three dots appear only on the folder that is open.*

1. Click the folder in the sidebar, then click the three dots next to its name.
2. Choose **Rename**, edit the name in place and press Enter.
3. Choose **Delete Folder** and confirm to remove it. Its pages are not deleted; they simply show up under **All Pages** again.

## Standard folders

When a Frappe app ships standard pages, installing or updating the app creates a folder named after the app and marks it as standard. A standard folder shows an info icon instead of the three dots, with the note **System generated folder cannot be edited or deleted**. Builder refuses to rename or delete it unless the site runs in developer mode, so the pages an app owns keep a stable home. Standard pages themselves also hide the **Folder** field in their settings. See [Standard pages](../code/standard-pages.md) for how pages get exported into an app.

## Frequently asked questions

**Do folders change the page address?** No. A page in the `Campaigns` folder with the route `spring-sale` is still served at `/spring-sale`. Use the route itself for nesting, such as `campaigns/spring-sale`, and the **Route Tree** view to see that structure.

**Can I nest folders?** No. Folders are one level deep.

**What happens to a folder's pages when I delete it?** Nothing beyond losing the grouping. The pages stay published or unpublished exactly as they were.

**Why can I not move a standard page?** The **Folder** field is hidden for standard pages because their folder is owned by the app. Turn off **Standard Page** in developer mode first if you really need to move one.
