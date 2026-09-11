---
title: "Site settings"
slug: "site-settings"
sidebar_position: 1
description: "General: favicon, homepage, language, auto WebP, auto dark mode, view tracking, landing page."
---

This page lists every field in the **Global** group of the Settings dialog, pane by pane in the order the dialog shows them. Open the dialog from the dashboard sidebar with **Settings**, or from the gear icon in the editor toolbar, where the same group sits below **Current Page**. Every change is saved as soon as you make it.

![The General pane of the Global group](images/site-settings-1.webp)

*The Global group has nine panes. Domains appears only on Frappe Cloud or in developer mode.*

## General

| Field | What it does |
| --- | --- |
| **Homepage** | The route served at the site root, picked from the site's published routes or typed by hand, such as `/home`. Protected pages and pages with a dynamic route are not offered. The same value is set by **Set As Homepage** in page settings. |
| **Language** | The `lang` HTML attribute of every page, such as `en`, `es` or `fr`. Defaults to `en`. A page can override it under **Meta**, **Language**. |
| **Favicon** | The icon next to the title in the browser tab. **Upload** accepts PNG or ICO; 32 by 32 px is recommended. A page can override it in its own **General** pane. |
| **Enable View Tracking** | Records a view for each visit to a published page, which feeds **Analytics**. Off by default. This is the framework's own tracking switch, so it also affects other web pages on the same Frappe site. See [Analytics](analytics.md). |
| **Auto convert images to WebP** | Converts every image uploaded through Builder to WebP. On by default. |
| **Disable Auto Dark Mode** | Stops pages from following the visitor's system dark mode. Off by default. See [Dark mode](../styling/dark-mode.md). |

## Users

| Field | What it does |
| --- | --- |
| **Search by name or email** | Filters the members and pending invitations below. |
| **Invite** | Opens **Invite Users** with one **Email addresses** field. Each address receives an invitation to join with the Website Manager role. |
| **Pending Invites** | Invitations not yet accepted, each with **Resend** and a cancel icon. |
| **Members** | Every enabled user with the Website Manager or System Manager role. System Managers carry an **Admin** badge, and you carry a **You** badge. |

See [Users and invitations](users.md).

## Code

| Field | What it does |
| --- | --- |
| **\<head\> HTML**, **\<body\> HTML**, **Client Script**, **Style** | HTML appended to every page's head and body, plus the global script and global style that load on every page. See [Global scripts and styles](../code/global-scripts.md). |

## Redirects

| Field | What it does |
| --- | --- |
| **Search redirects** | Filters the list by source or target. |
| **Add Redirect** | Opens a dialog with **Source**, **Target** and, under **Advanced**, **Redirect status** and **Forward query parameters**. |
| The list | One row per redirect. Click a row to edit it; the trash icon deletes it after you confirm. A badge shows a status other than 301 or the forwarding arrows. |

See [Redirects](redirects.md).

## Robots

| Field | What it does |
| --- | --- |
| **robot.txt** | The content served at `/robots.txt`. Click **Save** to apply; this editor does not autosave. |

See [Robots and indexing](robots-indexing.md).

## Domains

| Field | What it does |
| --- | --- |
| **Enter your domain** | The domain or subdomain to attach. Below it Builder shows the DNS record to create: a CNAME to the current site for a subdomain, or an A record to the server address for a root domain, each with a copy icon. |
| **Add Domain** | Checks DNS, then adds the domain. Each listed domain has a menu with **Set as Primary**, **Redirect to Primary**, **Disable Redirect**, **Retry** and **Remove Domain**, depending on its state. |

See [Custom domains](domains.md).

## Analytics

| Field | What it does |
| --- | --- |
| **Overview** | **Unique Visitors** and **Total Pageviews** for the chosen period, a chart of views over time, then **Top Pages** and **Top Referrers**. |
| **Filter by route** | Limits every number to routes containing the text. |
| The period select | **Today**, **Last 7 Days**, **Last 30 Days**, **This Year** or **Custom** with a date range. |

When view tracking is off the pane shows **View tracking is off** with an **Enable View Tracking** button instead. See [Analytics](analytics.md).

## Developer

| Field | What it does |
| --- | --- |
| **Execute Block Client Scripts in Editor**, **Prevent Click Emulation** | Whether and how block client scripts run inside the editor. See [Developer settings](../code/developer-settings.md). |

## AI

| Field | What it does |
| --- | --- |
| **Models** | The providers and models Bob can use, with **Add model** and a setup flow that runs first when no provider has a key. See [Set up an AI provider](../bob/ai-provider.md). |
