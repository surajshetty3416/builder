---
title: "Data script"
slug: "data-script"
sidebar_position: 2
description: "Fetch from doctypes, dynamic routes, other sites and external APIs, process, redirect, and pass data to the browser."
---

Learn how to write a data script that fetches records on the server and hands them to the page as page data, ready for blocks to bind to. The fetch samples read doctypes every Frappe site has; the route samples match the listing pages in [Dynamic routes](dynamic-routes.md).

## Open the data script

1. Open the page in the editor and click the **Code** tab in the left panel (Ctrl+Shift+K).
2. Click **Data Script** to open the **Page Data Script** dialog.
3. Write the script in the editor on the left and click **Save**. The **Data Preview** on the right runs the script and shows what it produced.

![The Page Data Script dialog with a script and its Data Preview](images/data-script-1.webp)

*The preview runs the saved script with the sample route variables from the Route popover, so it shows exactly what a visitor's render will use.*

## Assign to data

Everything you set on `data` becomes page data. Each key is one value a block can bind to.

```python
data.heading = "Countries"
data.total = frappe.db.count("Country")
```

Set `data.title` to change the browser title of the page, and `data.metatags` to a dict with `title`, `description` or `image` to override the [meta tags](../pages-and-publishing/meta-and-seo.md).

## Fetch a list

```python
data.countries = frappe.db.get_all(
    "Country",
    fields=["name", "code"],
    filters={"code": ["!=", ""]},
    order_by="name asc",
    limit_page_length=20,
)
```

`frappe.db.get_all` skips permission checks and returns every row unless you pass `limit_page_length`. `frappe.db.get_list` takes the same arguments and respects the visitor's permissions, which matters on a page guests can open.

## Fetch one document

```python
data.country = frappe.get_doc("Country", "India")
data.user = frappe.get_doc("User", frappe.session.user)
```

`frappe.get_doc` needs the document's name and returns it as a dict, child tables included. To look a name up first, use `frappe.db.exists`:

```python
name = frappe.db.exists("Country", {"code": "in"})
data.country = frappe.get_doc("Country", name) if name else None
```

## Read the route and query parameters

Route variables and query parameters both arrive in `frappe.form_dict`. On a page with the route `docs-listing/:slug`:

```python
slug = frappe.form_dict.slug
search = frappe.form_dict.get("q") or ""
```

A missing key reads as `None`. [Dynamic routes](dynamic-routes.md) shows the full list-and-detail pattern.

## Process before you bind

Rows are dicts, so you can add the fields the page needs, such as the address of each listing's detail page:

```python
for listing in data.listings:
    listing["route"] = "/docs-listing/" + listing["slug"]
    listing["label"] = listing["name"].upper()
```

## Redirect the visitor

When the script finds no record for the route variable, send the visitor back to the list:

```python
if not data.listing:
    redirect("/docs-listings")
```

`redirect(location, http_status_code=302)` stops the render and sends the visitor to `location`. In the editor's **Data Preview** it does nothing and the rest of the script still runs, so keep any code after it safe to execute.

## Fetch from outside the site

```python
data.posts = frappe.make_get_request("https://jsonplaceholder.typicode.com/posts")
```

A host that resolves to a private address returns nothing. On a site with server scripts enabled, `FrappeClient` is also in scope for reading another Frappe site with an API key; see [Data script API](data-script-api.md). [Show data from an external API](../recipes/external-api.md) adds binding and failure handling.

## Pass data to the browser

Only `data.page_data` reaches the visitor's browser, as `window.page_data`, for your [page scripts](../code/page-scripts.md) to read:

```python
data.page_data = {"languages": ["English", "Hindi"], "user": frappe.session.user}
```

:::note[The sandbox]
The script runs under RestrictedPython. There is no `import`, and the helpers in scope are a short list that grows when the site sets `server_script_enabled`. [Data script API](data-script-api.md) is the full inventory; if a call fails with an attribute error, it is not in your site's set.
:::

## Frequently asked questions

**Why is the data in my page stale?** It is not the script: a page with a data script is never served from the page cache. Check the editor's **Data Preview** and the saved script; the preview uses the last saved version, not unsaved edits.

**Can the script write to the database?** Not in the default sandbox. With `server_script_enabled` on, `frappe.new_doc` and `frappe.db.set_value` become available, but a data script runs on every visit, so keep writes in a whitelisted method called from a [client script](../code/page-scripts.md).

**Where does an error show?** Saving does not run the script; the **Data Preview** does, and a failure shows a toast, **There was an error while fetching page data**, with the last line of the traceback. On the live page a failing script renders the error page; fix it in the editor and reload.

**Does the script run for a guest on a protected page?** No. The check happens before rendering, so a guest gets the 403 page with its **Login** button and the script never runs. See [Protected pages and login](protected-pages.md).
