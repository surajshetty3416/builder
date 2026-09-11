---
title: "Dynamic routes"
slug: "dynamic-routes"
sidebar_position: 5
description: "Routes like /blog/:slug, reading the parameter in a data script, and building a list page plus a detail page."
---

Learn how to serve one page for many records by putting a route variable in its route, reading it in the data script, and linking to it from a list page. The example builds `docs-countries`, a list, and `docs-country/:code`, a detail page for each country.

## Set a dynamic route

1. Open the detail page in the editor and click the page title in the toolbar to open the **Route** popover.
2. Set **Route** to `docs-country/:code`. Any part that starts with a colon is a route variable, and you can use more than one, `shop/:category/:item`.
3. Open **URL Variables**, which appears as soon as the route holds a variable, and type a sample value under `code`, for example `in`.
4. Close the popover. The **Data Preview** and the canvas now render the record for `in`.

![The Route popover with the route docs-country/:code and a sample value for code](images/dynamic-routes-1.webp)

*The sample value is stored in your browser for this page, so each editor keeps its own and a visitor never sees it.*

The same field is [**Page Route**](../pages-and-publishing/page-settings.md) under **General** in **Settings**. Builder marks the page as a dynamic route when the route contains a colon, and the mark clears when you remove it.

## Read the variable in the data script

```python
code = frappe.form_dict.code
rows = frappe.db.get_all(
    "Country",
    filters={"code": code},
    fields=["name", "code", "time_zones"],
    limit_page_length=1,
)
if not rows:
    redirect("/docs-countries")
data.country = rows[0]
data.title = rows[0].name
```

Bind a heading to `country.name` and a paragraph to `country.time_zones`. The `redirect` sends a visitor with an unknown code back to the list; the `title` puts the country's name in the browser tab. See [Data script](data-script.md) for the rest of what the script can do.

## Link from the list page

On the list page, add each record's address in the data script and bind a link's `href` to it:

```python
data.countries = frappe.db.get_all("Country", fields=["name", "code"], order_by="name asc", limit_page_length=20)
for country in data.countries:
    country.route = "/docs-country/" + country.code
```

Make the card a collection over `countries`, bind its title to `name`, and give the link a **Data Key** with **Key** `route`, **Type** `attribute` and **Property** `href`. See [Repeating content](collections.md).

## Publish and check

1. Click **Publish** on both pages. A dynamic route only answers once the page is published; before that, use the [preview](../pages-and-publishing/preview-and-publish.md).
2. Open `/docs-countries` and follow a link. The address `/docs-country/in` renders India; `/docs-country/zz` redirects to the list.

A fixed route always wins over a dynamic one, so a page at `docs-country/all` is served for that address even while `docs-country/:code` exists.

## Set the canonical address

Every rendered address gets a `<link rel="canonical">` pointing at itself, which is right for most detail pages. When the same record is reachable at more than one address, set **Canonical URL** under **Meta** in **Settings**. The field is a template with page data in scope, so `https://example.com/countries/{{ country.code }}` renders the code of the current record. See [Meta and SEO](../pages-and-publishing/meta-and-seo.md).

## Frequently asked questions

**Can I use a query parameter instead?** Yes, and the script reads it the same way, `frappe.form_dict.get("code")`. A route variable gives each record a clean address that search engines index separately, which a query parameter does not.

**Why does the editor show the wrong record?** The sample value under **URL Variables** is stale. Open the **Route** popover and change it; the **Data Preview** refreshes at once. Opening the editor from a live dynamic page passes that page's route variables along automatically.

**What does a visitor get for a value with no record?** Whatever your script decides. Without a `redirect`, the page renders with `country` unset and every bound block falls back to its designed text, so add the redirect or a visibility condition on an empty-state block.

**Are dynamic pages cached?** No. Any page with a dynamic route or a data script is rendered on every request.
