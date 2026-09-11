---
title: "Create a blog listing and post pages"
slug: "blog"
sidebar_position: 5
description: "A listing page with a collection over a doctype and a post page on a dynamic route, sharing a navbar component, with excerpts, dates and images bound from page data."
---

Learn how to build a blog from two pages: a listing whose collection repeats over a doctype, and a post page on a dynamic route that serves every record, both sharing a navbar component. The example uses a small custom doctype, `Docs Article`, with the fields `title`, `slug`, `excerpt`, `body`, `cover_image` and `published_on`; any doctype with similar fields works.

## Create the listing page

1. Create a page, set its route to `docs-blog` in the **Route** popover, and open the **Components** tab (Ctrl+Shift+A).
2. Drag the navbar [component](../components/overview.md) of the template group you started from, **Margin Head** in this example, to the top of the page.
3. Open **Code** (Ctrl+Shift+K), click **Data Script** and save this [data script](../dynamic-content/data-script.md):

```python
months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
data.articles = frappe.db.get_all(
    "Docs Article",
    fields=["title", "slug", "excerpt", "cover_image", "published_on"],
    order_by="published_on desc",
    limit_page_length=20,
)
for article in data.articles:
    article.route = "/docs-blog/" + article.slug
    day = article.published_on
    article.date_label = "%d %s %d" % (day.day, months[day.month - 1], day.year)
```

4. Design one card: a row container holding an image and a column with a date, a heading, a paragraph and a link.
5. Right-click the card, choose **Repeat Block**, and pick `articles` under **Key** in the **Collection** section.
6. Bind the pieces through [**Data Key**](../dynamic-content/binding-data.md): the image gets **Key** `cover_image`, **Type** `attribute` and **Property** `src`; the date `date_label`, the heading `title` and the paragraph `excerpt`; the link gets `route` with **Type** `attribute` and **Property** `href`.

![The listing on the canvas with the collection selected and the Collection section open](images/blog-1.webp)

*The canvas repeats the card once per record; Layers lists it once because there is one design.*

The script builds the date label itself because the sandbox has no `strftime`, which imports code under the hood, and that is blocked. See [Repeating content](../dynamic-content/collections.md) for more on collections.

## Create the post page

1. Create a second page and set its route to `docs-blog/:slug`, a [dynamic route](../dynamic-content/dynamic-routes.md).
2. Under **URL Variables**, type a real value such as `slow-mornings` so the canvas has a record to show.
3. Drag the same navbar component to the top, so both pages follow it when you update their instances.
4. Save this data script:

```python
rows = frappe.db.get_all(
    "Docs Article",
    filters={"slug": frappe.form_dict.slug},
    fields=["title", "slug", "excerpt", "body", "cover_image", "published_on"],
    limit_page_length=1,
)
if rows:
    data.article = rows[0]
    data.title = data.article.title
else:
    redirect("/docs-blog")
```

5. Add a heading bound to `article.title`, a paragraph bound to `article.excerpt`, an image whose `src` is bound to `article.cover_image`, a text block bound to `article.body` for the text, and a link back to `/docs-blog`.

![The Route popover of the post page with a sample value for slug](images/blog-2.webp)

*The sample value only affects your editor; a visitor's address supplies the real route variable.*

The `body` field holds HTML from a text editor and is inserted as it is, so only trusted editors should write it. `data.title` sets the browser tab; [Set page metadata from a data script](dynamic-metadata.md) adds the description and image.

## Publish and check

1. Click **Publish** on both pages.
2. Open `/docs-blog` and follow a card. The post renders at `/docs-blog/slow-mornings`.
3. Open `/docs-blog/nothing-here`. The script redirects to the listing.

![The published post with the shared navbar, the date, the cover image and the body](images/blog-3.webp)

*The navbar is a component instance: a change to the component reaches each page once you update its instance and publish.*

## Frequently asked questions

**Can I use Blog Post from a Frappe app instead of a custom doctype?** Yes. Change the doctype and field names in both scripts; the bindings stay the same. A doctype that already has a route field saves you the `article.route` line.

**Why does the listing show every record, even unpublished ones?** `frappe.db.get_all` skips role checks. Add a filter such as `{"published": 1}`, or use `frappe.db.get_list`, which respects what the visitor may read.

**The date shows as 2026-08-12 on the canvas. Why?** You bound `published_on` instead of `date_label`. The raw field is a date object and prints in ISO form.
