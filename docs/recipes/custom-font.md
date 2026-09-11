---
title: "Add a custom font"
slug: "custom-font"
sidebar_position: 4
description: "Upload a font file as a User Font, pick it in Typography or make it a font token, and what happens on the published page."
---

Learn how to upload a font file of your own, use it on any block or through a font token, and what the published page does to load it.

## Upload the font

1. Select a text block and, under **Typography**, open the **Family** list.
2. Click **Upload Font** and pick a `.woff2`, `.woff`, `.ttf` or `.otf` file. Builder reads the font's name from the file itself, uploads the file to the site and applies the family to the selected block.
3. Find the font under **Custom** in the **Family** list of every block on the site from now on.

![The Family list with an uploaded font under Custom and the Upload Font button](images/custom-font-1.webp)

*Dropping a font file anywhere on the canvas does the same, and also accepts `.eot`. Google Fonts stay in the list under Default.*

Each file is registered under the name written inside it, so a bold cut uploaded separately appears as its own family. Behind the scenes the font is a User Font record on the site with the file attached; the editor loads it into the canvas the moment it is uploaded.

## Make it a font token

A font token lets every heading switch typeface in one edit; [Typography](../styling/typography.md) covers creating one from the token manager. The quickest route starts from the block you just styled:

1. With the block still selected, open the **Family** list and click **Save as Token**.
2. Name the token, for example `display`, and save it. The block now uses the token instead of the family.
3. On any other block, open **Family** and choose the token under **Design tokens**.

![The Fonts tab of Design Tokens with a token pointing at the uploaded font](images/custom-font-2.webp)

*The token lives under Fonts in Design Tokens (Ctrl+Shift+V). Change its family there and every block that uses it follows.*

## What the published page loads

When a page uses an uploaded font, directly or through a token, its head gets an `@font-face` rule for that family pointing at the uploaded file, with `font-display: swap`, so text shows in a fallback face until the file arrives. Fonts from the Google catalog get a Google Fonts stylesheet link instead. A font that no block on the page uses is not loaded at all. [How a page is rendered](../code/how-a-page-renders.md) shows where these tags sit.

## Frequently asked questions

**How do I remove a font?** The editor has no delete button. Open the User Font list in the desk at `/app/user-font` and delete the record there; the family disappears from the **Family** lists on the next reload. Blocks still set to it fall back to the browser default.

**Does the font travel when I copy blocks to another site?** The block keeps the family name, and after a cross-site paste Builder offers to import fonts the pasted page still loads from the original site. See [Paste from the clipboard](paste-from-clipboard.md).

**Can I upload every weight?** Yes, one file at a time. Because each file registers under its own name, pick the family for the regular cut and the bold cut's family for bold text, rather than changing **Weight**.

**Where is the file stored?** In the site's file manager, as a public file, so the published page can serve it to anyone.
