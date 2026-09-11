---
title: "Build a landing page from scratch"
slug: "landing-page"
sidebar_position: 1
description: "Start from scratch and build a hero, a feature row, a testimonial and a call to action with containers, block templates and tokens; publish it as the home page."
---

Learn how to build a landing page from an empty page: a hero from a block template, a feature row of three containers, a testimonial, a call to action colored by a design token, and how to make the result the site's home page.

## Know the shape you are building

Aurora, one of the [template groups](../getting-started/templates.md) in the **New** picker, has the shape this recipe builds: a hero, a row of features, social proof, then a call to action. Open it from the picker to study how each section is put together, or start a page from it and skip the recipe.

![The Aurora home page in the editor, with its sections listed in Layers](images/landing-page-1.webp)

*Aurora's sections are plain containers stacked in the root. The navbar and footer are components shared with its other pages.*

## Start with a hero

1. On the dashboard, click **New**, then **Start from scratch**. The editor opens on an empty page.
2. Press Ctrl+Shift+I to open **Insert** and drag **Hero 1** from **Structure** onto the page.
3. Double-click the headline and the paragraph to write your own copy, then select each button to change its text.

![Hero 1 dropped on the empty page with the Insert tab open](images/landing-page-2.webp)

*The template becomes ordinary blocks with no link back, so reshape them freely. See [Block templates](../canvas-and-blocks/block-templates.md).*

## Add a feature row

1. Press C and draw a container under the hero.
2. In **Layout**, set **Direction** to the right arrow and **Gap** to `24`, and in **Spacing** give it some **Padding**.
3. Draw three containers inside it and give each a **Width** of `30%` and a **Padding** of `24`.
4. Press T and draw a heading and a paragraph in each, then set the heading's **Weight** under **Typography**.

![The feature row selected, three cards in a stack with Direction set to a row](images/landing-page-3.webp)

*Each card is a stack of its own. Give the row Wrap for more than three cards. See [Layout and spacing](../styling/layout-and-spacing.md).*

## Define the accent color once

1. Press Ctrl+Shift+V to open **Design Tokens** and click **Add Token**.
2. Name it `accent`, pick a light value, then a dark value in the third cell, and press Enter.

![The Design Tokens popup with the accent token](images/landing-page-4.webp)

*A token with a dark value restyles itself in dark mode. See [Design tokens](../styling/design-tokens.md).*

## Add social proof and a call to action

1. Drag **Testimonial 1** from **Structure** under the feature row and replace its quote, name and logo.
2. Draw a container below it, click the center cell of **Placement** in **Layout**, and set a generous **Padding** in **Spacing**.
3. Click the **Background** square under **Style**, type `acc` and pick the token.
4. Draw a heading and a line of text inside, set their **Text Color** to white, then drag **Button** from **Basic** beneath them.

![The call to action selected, with the accent token in its Background](images/landing-page-5.webp)

*The token's name shows in the field instead of a color. Changing the token later recolors every block that uses it.*

## Make it the home page

1. Click **Publish**.
2. Go back to the dashboard, click **Settings** in the sidebar and stay on **General** of the [site settings](../site/site-settings.md).
3. Under **Homepage**, pick the page's route from the list. The page now answers at the site root as well.

![The General pane of the site settings with the new page as Homepage](images/landing-page-6.webp)

*Only published routes are offered. To undo, click the x in the field, or unpublish the page.*

## Frequently asked questions

**Why is my row not centered on the page?** The root centers its children, but a container you draw gets a fixed width. Set the row's **Width** to **Stretch** so it spans the page, then use **Padding** for the inset.

**How do I keep the hero and the call to action in step?** Save the call to action as a component with **Save as Component** and reuse it on other pages; the hero is usually unique to each page. See [Create a component](../components/create-component.md).

**What about mobile?** Show the mobile view and set the feature row's **Direction** to the down arrow while it is active, then give each card a **Width** of `100%`. The [two-column recipe](two-column-section.md) walks through the same move.

**Can I rename the route before publishing?** Yes. Click the page title in the toolbar and change **Route**, or open the gear and set **Page Route** under **General**.
