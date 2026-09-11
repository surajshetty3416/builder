---
title: "Edit and extend with Bob"
slug: "edit-and-extend"
sidebar_position: 4
description: "Change an existing page, match the site's style, reuse components and tokens, add related pages and dynamic routes, wire forms and data."
---

Learn how to ask Bob for changes to a page that already exists, keep new work consistent with the rest of the site, and grow the site with related pages and live data. Every request here is a sentence in the **Bob AI** tab; the page stays editable by hand between requests.

## Ask for a change

1. Open the page and press Ctrl+Shift+O.
2. Describe the change: "make the hero headline bigger", "round every button", "translate the page to Hindi".
3. To point Bob at a block, select it on the canvas or in the Layers tab, then click the dashed chip with its name above the prompt box. The block appears under **Context:** and travels with the message.
4. Send. Small, targeted edits are made without questions.

![A selected block attached as context above the prompt box](images/edit-and-extend-1.webp)

*Selecting alone sends nothing; only attached blocks go with the request. Click the x on a chip to drop it.*

A request that affects many blocks is applied to every match in one go: Bob searches the page for the full set first, so a translation covers every heading, paragraph and button.

## Check what changed

1. Read the reply; it names the concrete changes.
2. Click the "blocks updated" row under it to list each block and what changed on it.
3. Click a block in the list to select it on the canvas, or a script to open it in the Code tab.

![A reply expanded to show the two blocks it changed](images/edit-and-extend-2.webp)

*The list is kept with the message, so it is still there after a reload.*

## Match the site's style

On a site with designed pages, a new page follows the site by default: Bob reads them for the fonts, colors, spacing rhythm and shared components, and builds to match without asking about style. Name the reference when it matters: "match the About page". Bob reuses that page's exact fonts, colors and design tokens rather than inventing new values.

When Bob builds, it stores the palette and the two font families as design tokens in the **Design Tokens** tab, so retheming the site later is a token edit. Ask "make this navigation bar a component" and Bob turns the section into a component, exactly as built; on other pages it embeds the site's existing components for the navigation bar and footer instead of rebuilding them. See [Design tokens](../styling/design-tokens.md) and [Components](../components/overview.md).

## Add pages and dynamic routes

Bob builds one page at a time. To add a page, create it from the dashboard, open Bob there, and ask for "an About page that matches Home". For a detail page, ask for the route you want: "make this the detail page for partners at `partners/:partner_id`". Bob sets the route, refuses one another page already owns, writes the data script that loads the record from the route variable, and binds the blocks to it. It can also set the page title, meta description and meta image on request. See [Dynamic routes](../dynamic-content/dynamic-routes.md).

## Wire data and forms

For a list of real records (events, products, team members), Bob first looks for a doctype that already holds them, then writes the data script and binds a collection to it. If nothing suitable exists, it proposes a new doctype and sample records, each behind a **Needs your OK** card. For a form that should keep entries, ask "make this form store its entries": after your OK, Bob creates a place for the submissions and a script that sends the form's fields there, and its reply links to the entries in Desk. Interaction such as a scroll reveal becomes a named page script in the Code tab.

## Frequently asked questions

**Bob changed more than I asked.** Attach the block you mean and say "only this block". For a whole page, ask for small steps and use **Revert** on any step that went too far.

**Can Bob edit the About page from here?** No. It can read it, and it will, but edits apply to the open page only. Open the About page and ask there.

**Why did Bob not add animation?** Pages are built still unless you ask for movement. Ask for it in a follow-up and it arrives as a page script you can edit.
