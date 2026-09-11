---
title: "Preview and publish"
slug: "preview-and-publish"
sidebar_position: 4
description: "Preview the draft on the preview screen, publish, publish changes, unpublish, and what visitors see in between."
---

Learn how to check the draft of a page as a visitor would see it, put it live, and take it down again. Along the way you will see exactly which parts of a page wait for publish and which reach visitors the moment you change them.

## Preview the draft

1. In the editor, click the play icon in the toolbar, or press Ctrl+P. Builder saves the draft and opens the preview screen.
2. Click the monitor, tablet or phone icon at the top to switch the width, or drag the gray handles on either side to any width.
3. Click the moon icon to see the page in dark mode.
4. Click **Back to builder** or press Esc to return to the editor.

![The preview screen with the draft rendered at desktop width](images/preview-and-publish-1.webp)

*The preview runs the data script and page scripts exactly like the live page, using the draft's blocks.*

The server renders the preview from the draft, so it shows dynamic content and scripts, not just the canvas. Only users who can open the editor can reach it.

## Publish

1. Click **Publish** in the toolbar. On a page that is already live with a draft, the button reads **Publish Changes**.
2. Wait for the button to finish loading; Builder opens the live page in a new tab.
3. Later, click the arrow icon next to the page title to open the live page again.

![The publish menu with Version History and Unpublish](images/preview-and-publish-2.webp)

*The same Publish button sits on the preview screen, and the command palette has a Publish Page command.*

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/pages-and-publishing/clips/preview-and-publish-1.mp4" controls muted loop playsinline></video>

*Publishing opens the page in a browser tab named builder-preview, so the arrow next to the page title reuses and reloads that tab instead of opening another.*

Publishing does three things. It marks the page as published so its route serves visitors. It saves a version of the draft in [Version history](version-history.md) and makes the draft the live blocks, leaving no draft behind. And it regenerates the dashboard card's preview image in the background.

## What waits for publish, and what does not

Only the blocks on the canvas are staged. Everything else you change in the editor is saved immediately and, on a published page, visible to the next visitor without a publish:

- [Page settings](page-settings.md): title, route, favicon, protected page, indexing, folder.
- [Meta description, meta image, canonical URL and language](meta-and-seo.md).
- The head and body HTML, the [data script](../dynamic-content/data-script.md), and [page scripts and styles](../code/page-scripts.md).
- [Design tokens](../styling/design-tokens.md) and [site settings](../site/site-settings.md), which are shared across pages.

So renaming a route on a live page moves it at once, while a headline you rewrote waits in the draft until you click **Publish Changes**.

## Unpublish

1. Click the arrow next to **Publish** and choose **Unpublish**, or use the same item in a page card's menu on the dashboard.
2. Read the confirmation and click **Confirm**. The toast **Page unpublished** appears.

![The unpublish confirmation](images/preview-and-publish-3.webp)

*Settings, General also has Publish and Unpublish buttons next to the page's status.*

An unpublished page returns a 404 to visitors. Its blocks, draft and versions stay intact, so publishing again restores it. If the page was the site's home page, that setting is cleared and the site root stops serving it until you pick another home page.

## Frequently asked questions

**Why does the button say Publish and not Publish Changes?** Because there is no draft: either the page has never been edited since its last publish, or it has never been published at all. Publish Changes appears only when a live page has a draft waiting.

**Can I publish a page with a dynamic route?** Yes. Set a sample value under **URL Variables** in the toolbar popover so the new tab opens a real record, then publish as usual. See [Dynamic routes](../dynamic-content/dynamic-routes.md).

**Does unpublishing delete anything?** No. It only stops the route from being served; delete the page from the dashboard if you want it gone.
