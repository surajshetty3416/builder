---
title: "Page settings"
slug: "page-settings"
sidebar_position: 5
description: "Every field on the page General tab: title, route, protected page, standard page, homepage, dynamic route syntax."
---

This page lists every field in the **Current Page** group of the Settings dialog, pane by pane, plus the two fields in the toolbar's page popover. Open the dialog with the gear icon in the toolbar; every change is saved as soon as you make it, whether or not the page is published.

![The General pane of the Settings dialog](images/page-settings-1.webp)

*The Current Page group has four panes: General, Code, Meta and Analytics.*

## General

| Field | What it does |
| --- | --- |
| **Page Title** | The page's name in the dashboard, the browser tab and the default meta title. New pages start as `My Page`. |
| **Page Route** | The address after the site's domain, such as `about` or `blog/:slug`. Leading and trailing slashes and dots are removed and the route is capped at 139 characters. A route containing `:name` makes the page a dynamic route, and the page's data script receives each variable by name. See [Dynamic routes](../dynamic-content/dynamic-routes.md). New pages get `pages/<page id>`. |
| **URL** | Read only. The full public address built from the site's origin and the route. Click it to open the page. |
| **Status** | Read only. **Published**, **Published with limited access** (published and protected) or **Draft** (not published). The button next to it publishes or unpublishes the page without opening a new tab. |
| **Favicon** | An icon for this page only, overriding the site favicon set under **Global**, **General**. **Upload** accepts PNG or ICO; 32 by 32 px is recommended. |
| **Homepage** | **Set As Homepage** serves this page at the site root by writing its route into the site settings. The button becomes **Unset Homepage** on the current home page. Unpublishing the home page clears the setting. |
| **Protected Page** | Only logged-in users can open the page; a guest is asked to log in. Disabled on the home page. Published protected pages show a shield icon on the dashboard. See [Protected pages](../dynamic-content/protected-pages.md). |
| **Disable Indexing** | Adds `<meta name="robots" content="noindex, nofollow">` to the page. |
| **Standard Page** | Marks the page for export into a Frappe app. Shown only when the site runs in developer mode or the page is already standard; the switch can only be changed in developer mode. See [Standard pages](../code/standard-pages.md). |
| **App** | Shown for standard pages. The installed app the page is exported to. A toast reminds you to pick one if it is empty. |
| **Folder** | The dashboard folder the page sits in; **Home** means none. Hidden for standard pages. See [Organize pages with folders](folders.md). |

## Code

![The Code pane with the head and body HTML editors](images/page-settings-2.webp)

*Both editors are read only while the site is in read-only mode.*

| Field | What it does |
| --- | --- |
| **\<head\> HTML** | HTML appended at the end of the page's `<head>`: extra meta tags, link tags, styles and scripts. |
| **\<body\> HTML** | HTML appended at the end of the page's `<body>`, typically analytics or third-party scripts. |

Scripts and styles you write for the page itself live in the editor's **Code** tab, not here. See [Page scripts](../code/page-scripts.md).

## Meta

| Field | What it does |
| --- | --- |
| **Title** | The same value as **Page Title**. |
| **Description** | The meta description. Falls back to the page title when empty. |
| **Meta Image** | The image for link previews. Falls back to the preview image Builder renders on publish, and doubles as the page's card image on the dashboard. |
| **Social Preview** | Read only. A card showing the route, title, description and image as a link preview would. |
| **Canonical URL** | The preferred address for search engines. Defaults to the page's own URL, or the site root for the home page. |
| **Language** | The `lang` attribute of the page, such as `en` or `de`. Falls back to the site's default language. |

[Meta and SEO](meta-and-seo.md) walks through these fields with the result in mind.

## Analytics

| Field | What it does |
| --- | --- |
| **Page Analytics** | Visits for this page's route over a chosen range, with top referrers and what visitors clicked. Shows a notice instead when tracking is off. See [Analytics](../site/analytics.md). |

## The toolbar popover

![The page title popover with a dynamic route and its URL Variables](images/page-settings-3.webp)

*Only pages whose route contains a variable show the URL Variables section.*

Clicking the page title in the toolbar opens a smaller popover for the two fields you change most.

| Field | What it does |
| --- | --- |
| **Page Title** | The same field as in General. |
| **Route** | The same field as **Page Route**. The hint reads: The URL path for this page. For variables, use colon (e.g. /users/:id). |
| **URL Variables** | One field per route variable. The value you enter is a sample used only inside the editor: the canvas and the preview run the data script with it, and the toolbar shows it in place of the variable. It is remembered per page in your browser and never saved to the site. |
