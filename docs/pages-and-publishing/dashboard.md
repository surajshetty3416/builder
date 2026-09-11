---
title: "The dashboard"
slug: "dashboard"
sidebar_position: 1
description: "Page list, search and sort, page cards, duplicate, move, delete, and the difference between a draft and a published page."
---

Learn how to find, sort, copy, move and delete pages from the dashboard, and how to tell whether a page is live, unpublished or carrying a draft. The dashboard is the screen at `/builder` that lists every page on the site.

## Read the cards

![The dashboard in grid view with template group pages and their folders](images/dashboard-1.webp)

*Cards show the page's meta image when one is set, otherwise a preview Builder renders after each publish.*

Each card shows a preview, the title and when the page was last edited. A globe icon marks a published page anyone can open, a shield icon a published page for [logged-in users only](../dynamic-content/protected-pages.md); no icon means unpublished. Click a card to open the editor.

The three icons on the right switch the layout:

- **Grid** shows cards.
- **List** adds the route, a green **Published** badge and who last updated the page.
- **Route Tree** groups pages by route segment, so `blog` and `blog/:slug` sit together, with **Expand** and **Collapse** for every branch.

![The list view with routes and who last updated each page](images/dashboard-2.webp)

*In list view only a published page shows a globe or shield before its route and a green Published badge.*

## Search, filter and sort

1. Type in **Filter by title or route** to narrow the list; both fields are matched.
2. Open **Type** to keep only **Draft**, **Published** or **Unpublished** pages, or pick **All**.
3. Open the sort menu to order by **Last Created**, **Last Modified**, **Alphabetically (A-Z)** or **Alphabetically (Z-A)**.
4. Click **Load More** at the bottom when the site has more pages than one screen.

![The route tree view](images/dashboard-4.webp)

*The Type and sort menus disappear in Route Tree view, where the whole site is loaded and sorted by route.*

The three types are independent states, not steps on one ladder. **Published** means the page is live at its route. **Unpublished** means it is not, whether never published or taken down. **Draft** means the page has edits saved since its last publish, so a brand-new page and a published page you edited yesterday both count. A page can be published and a draft at once; the editor shows this as [**Publish Changes**](preview-and-publish.md).

## Act on a page

![The card menu with Duplicate, View Page, Unpublish, View in Desk and Delete](images/dashboard-3.webp)

*View Page and Unpublish only appear for published pages; Delete is hidden for standard pages.*

1. Click the three dots on a card or list row.
2. Choose **Duplicate** to copy the page. The copy keeps the title, folder, blocks, scripts and published state, gets a placeholder route such as `pages/page-1a2b3c4d`, and opens in the editor.
3. Choose **View Page** to open the live page in a new tab, or **Unpublish** to take it down after a confirmation.
4. Choose **View in Desk** to open the underlying record in the Frappe desk.
5. Choose **Delete** and confirm. The page goes together with its [versions](version-history.md) and Bob sessions.

## Move several pages at once

1. Press and hold on a card for a moment until it turns gray; the dashboard switches to selection mode.
2. Click a card to select only it, hold Ctrl or Cmd and click to add or remove one, or hold Shift to select a range.
3. Click **Move To Folder**, pick a folder in **Select Folder** and click **Submit**. **Home** means no folder.
4. Press Esc to leave selection mode.

See [Organize pages with folders](folders.md) for the rest of the folder workflow.

## Frequently asked questions

**Why does the Draft filter show a published page?** Because a draft holds the edits made since the last publish and says nothing about whether the page is live. Every edit autosaves into the draft, so a published page you touched today has one until you publish it.

**Where is the New button?** At the top right of the dashboard. It opens the template picker described in [Templates](../getting-started/templates.md); choosing **Start from scratch** creates a blank page.

**Can I sort the tree?** No. Route Tree always sorts by route and ignores the Type filter, but the search box still applies.
