---
title: "Dynamic routes"
slug: "dynamic-routes"
sidebar_position: 5
description: "Routes like /blog/:slug, reading the parameter in a data script, and building a list page plus a detail page."
---

Learn how to serve one page for many records by putting a route variable in its route, reading it in the data script, and linking to it from a list page. The example builds `docs-listings`, a list, and `docs-listing/:slug`, a detail page for each listing.

## Set a dynamic route

1. Open the detail page in the editor and click the page title in the toolbar to open the **Route** popover.
2. Set **Route** to `docs-listing/:slug`. Any part that starts with a colon is a route variable, and you can use more than one, `shop/:category/:item`.
3. Open **URL Variables**, which appears as soon as the route holds a variable, and type a sample value under `slug`, for example `casa-branca`.
4. Close the popover. The **Data Preview** and the canvas now render the record for `casa-branca`.

![The Route popover with the route docs-listing/:slug and a sample value for its route variable](images/dynamic-routes-1.webp)

*The sample value is stored in your browser for this page, so each editor keeps its own and a visitor never sees it.*

The same field is [**Page Route**](../pages-and-publishing/page-settings.md) under **General** in **Settings**. Builder marks the page as a dynamic route when the route contains a colon, and the mark clears when you remove it.

## Read the variable in the data script

```python
listings = [
    {"slug": "casa-branca", "name": "Casa Branca", "town": "Cascais", "price": "₹7.8 Cr"},
    {"slug": "the-dusk-house", "name": "The Dusk House", "town": "Sintra", "price": "₹6.4 Cr"},
]
matches = [row for row in listings if row["slug"] == frappe.form_dict.slug]
if matches:
    data.listing = matches[0]
    data.title = matches[0]["name"]
else:
    redirect("/docs-listings")
```

Bind a heading to `listing.name` and a paragraph to `listing.price`. The `redirect` sends a visitor with an unknown `slug` back to the list; the `title` puts the listing's name in the browser tab, and [Set page metadata from a data script](../recipes/dynamic-metadata.md) adds a description and image per record. The listings sit in the script to keep the example short; on a real site they come from a doctype through `frappe.db.get_all`. See [Data script](data-script.md) for the rest of what the script can do.

## Link from the list page

On the list page, add each record's address in the data script and bind a link's `href` to it:

```python
data.listings = [
    {"slug": "casa-branca", "name": "Casa Branca", "town": "Cascais", "price": "₹7.8 Cr"},
    {"slug": "the-dusk-house", "name": "The Dusk House", "town": "Sintra", "price": "₹6.4 Cr"},
]
for listing in data.listings:
    listing["route"] = "/docs-listing/" + listing["slug"]
```

Make the row a collection over `listings`, bind its title to `name`, and give the link a **Data Key** with **Key** `route`, **Type** `attribute` and **Property** `href`. See [Repeating content](collections.md).

## Publish and check

1. Click **Publish** on both pages. A dynamic route only answers once the page is published; before that, use the [preview](../pages-and-publishing/preview-and-publish.md).
2. Open `/docs-listings` and follow a link. The address `/docs-listing/casa-branca` renders Casa Branca; `/docs-listing/zz` redirects to the list.

A fixed route always wins over a dynamic one, so a page at `docs-listing/all` is served for that address even while `docs-listing/:slug` exists.

## Set the canonical address

Every rendered address gets a `<link rel="canonical">` pointing at itself, which is right for most detail pages. When the same record is reachable at more than one address, set **Canonical URL** under **Meta** in **Settings**. The field is a template with page data in scope, so `https://example.com/listings/{{ listing.slug }}` renders the `slug` of the current record. See [Meta and SEO](../pages-and-publishing/meta-and-seo.md).

## Frequently asked questions

**Can I use a query parameter instead?** Yes, and the script reads it the same way, `frappe.form_dict.get("slug")`. A route variable gives each record a clean address that search engines index separately, which a query parameter does not.

**Why does the editor show the wrong record?** The sample value under **URL Variables** is stale. Open the **Route** popover and change it; the **Data Preview** refreshes at once. Opening the editor from a live dynamic page passes that page's route variables along automatically.

**What does a visitor get for a value with no record?** Whatever your script decides. Without a `redirect`, the page renders with `listing` unset and every bound block falls back to its designed text, so add the redirect or a visibility condition on an empty-state block.

**Are dynamic pages cached?** No. Any page with a dynamic route or a data script is rendered on every request.
