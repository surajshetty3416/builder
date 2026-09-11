---
title: "Dynamic content, explained"
slug: "overview"
sidebar_position: 1
description: "How data scripts, data keys, collections and dynamic routes fit together to make a page render from your database."
---

After this page you will be able to name the four pieces that turn a designed page into one that renders from your database, the data script, page data, data keys and collections, and decide which of them a task needs.

## One render, four pieces

A page in Frappe Builder is static until you give it a data script. With one, every visit runs the script on the server, the values it produces become page data, blocks that carry a data key print those values, and a collection repeats a block for every record in a list. A dynamic route lets a single page do this for many records, one per address. The visitor receives finished HTML; no browser code is involved.

## The data script

The data script is Python that runs on the server before the page renders. It receives an empty `data` object and fills it, here from a `Listing` doctype of your own:

```python
data.listings = frappe.db.get_all("Listing", fields=["name", "town", "slug"], limit_page_length=10)
```

It runs in a restricted sandbox, so it can read documents and call a short list of helpers but cannot import modules or write to the database. Which helpers are in scope depends on whether the site enables server scripts; [Data script API](data-script-api.md) lists both sets. The editor runs the same script for you and shows the result in the **Data Preview**, so you see real values on the canvas while you design. See [Data script](data-script.md).

## Page data and data keys

Every key you set on `data` becomes page data. A block reaches into it through its **Data Key** section: **Key** names the value, **Type** says whether it replaces the block's text, an attribute or a style, and **Property** says which one. A text block bound to `heading` prints `data.heading`; an image bound to `photo` with type `attribute` and property `src` shows that file. Keys use dots for nested values, `listing.name`. When the value is missing the block keeps the content you designed, so an empty result never leaves a broken page. See [Binding blocks to data](binding-data.md).

## Collections

A collection is a container that repeats its child once per record of a list in page data. The child is designed once; every copy follows its layout and styles. Blocks inside a collection bind to the fields of the current record rather than to the whole of page data, so a card inside `listings` binds its title to `name`, not `listings.name`. Collections nest: a list field on each record can drive an inner collection. See [Repeating content](collections.md).

## Dynamic routes

A route can hold a variable, `docs-listing/:slug`. The page then answers every address that fits the pattern, and the data script reads the variable from `frappe.form_dict` to fetch the matching record. The list page links to it by writing each record's address into page data. See [Dynamic routes](dynamic-routes.md).

## What the visitor receives

The server puts the values into the HTML and sends it. A page with a data script or a dynamic route is never served from the page cache, so the data is always current. Only `data.page_data` is copied to the browser, as `window.page_data`, for your [client scripts](../code/page-scripts.md); everything else stays on the server. A protected page checks the visitor's login before the script runs, and inside the script `frappe.session.user` tells you who is looking. See [Protected pages and login](protected-pages.md).

## Where to go next

Start with [Data script](data-script.md) to fetch your first list, then bind a block to it in [Binding blocks to data](binding-data.md). Components can carry a data script of their own; see [Components with their own data](../components/component-data.md).
