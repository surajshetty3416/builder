---
title: "Build your first site"
slug: "first-site"
sidebar_position: 5
description: "Twenty minutes from a template to a published page: edit text, swap an image, restyle a button, check mobile, publish."
---

Learn how to go from an empty dashboard to a published page in about twenty minutes. You will start from the Fronds template, change its words and picture, restyle a button, check the mobile view and publish. Every later guide builds on what you do here.

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/getting-started/clips/first-site-1.mp4" controls muted loop playsinline></video>

*Using a template also installs the components, tokens and fonts the page relies on, so the Fronds navbar and palette arrive with it.*

## Before you start

You need a site with Builder installed and a login that can open `/builder`. If you do not have one yet, see [Install and set up](install.md).

## 1. Create a page from a template

1. Open the dashboard at `/builder` and click **New**.
2. Pick **Fronds** from the gallery, then click **Use template** on the **Landing** page.
3. Wait a moment while Builder copies the page and its components, then the editor opens on your new page.

![The Fronds template group with Landing, About and Contact](images/templates-2.webp)

*Each group is a small site. Use one page, or all of them at once.*

## 2. Edit the text

1. Double-click the headline **Bring something growing home** on the canvas.
2. Select the words and type your own headline. The small **H1 H2 H3** toolbar changes the heading level.
3. Click anywhere outside the text to finish, then do the same for the paragraph below it.

![The headline in edit mode with the heading level toolbar](images/first-site-2.webp)

*Editing text in place. The Layers tab highlights the block you are in.*

## 3. Swap the image

1. Click the plant photo once to select it.
2. In the properties panel, open **Image Options** and click the **Image URL** field.
3. Click **Upload** to pick a file from your computer, or paste an image address, then close the popover.
4. Choose **Fill & Crop** under **Image Fit** if the new photo has a different shape.

![Image Options for the selected photo](images/first-site-3.webp)

*Serve Locally copies a remote image to your site and converts it to WebP.*

## 4. Restyle the button

1. Click the **Browse the collection** button.
2. In the **Style** section, click the **Background** color square and pick a color.
3. Change **Radius** to round the corners more or less.
4. Click the plus icon next to **Background**, choose **On Hover**, and pick a slightly darker color for the hover state.

![The Style section for the button](images/first-site-4.webp)

*Fronds already lowers the opacity on hover, and the accent color is a design token rather than a fixed color.*

## 5. Check the mobile view

1. Click the phone icon in the small bar above the page. A mobile canvas appears next to the desktop one.
2. Hold Ctrl or Cmd and click the icon to show only the mobile view.
3. Scroll through the page. Anything you change while the mobile view is active applies to mobile only, so you can shrink a headline here without touching the desktop size.

![The page rendered at the mobile breakpoint](images/first-site-5.webp)

*Fronds already adapts; your own sections may need a smaller font size or a single column.*

## 6. Name the page and publish

1. Click the gear icon in the toolbar to open **Settings**.
2. Under **General**, set **Page Title** to what the browser tab should say and **Page Route** to the address you want, for example `home`.
3. Close the dialog and click **Publish**.
4. Click the arrow next to the page title in the toolbar to open the live page in a new tab.

![The publish menu with Version History and Unpublish](images/first-site-6.webp)

*After the first publish the button reads Publish Changes whenever the draft differs from the live page.*

## What you built

You now have a live page at your route, a draft that autosaves as you work, and a first version in [Version History](../pages-and-publishing/version-history.md). The other two Fronds pages are one click away in the template picker. From here, read [Adding blocks](../canvas-and-blocks/adding-blocks.md) to add a section of your own, or [Design tokens](../styling/design-tokens.md) to change the colors of the whole site at once.

## Frequently asked questions

**Can I switch templates later?** No. A template is copied into your page, so to change direction create a new page from another template and move your content across.

**What if I made a mess?** Press Ctrl+Z to undo, or open **Version History** from the arrow next to Publish and restore the last version.

**Where did the About and Contact pages go?** They are still in the template. Open **New**, pick **Fronds** again and click **Use all 3 pages** to import the set, or use them one at a time.

**Does publishing change the address?** No. The route you set under General is the address, whether the page is published or not. Unpublished pages return a 404 to visitors.
