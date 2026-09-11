---
title: "Use Jinja in an HTML block"
slug: "jinja-in-html"
sidebar_position: 12
description: "Server-side templating inside an HTML block with page data, loops and conditions, and what the canvas shows versus the published page."
---

Learn how to write Jinja inside an [HTML block](../code/html-and-embeds.md) so the server fills it from page data, iterating over records and branching on values, and what to expect on the canvas compared with the published page. The example prints an archive list of the articles from [Create a blog listing and post pages](blog.md).

## Prepare the page data

1. Open **Code** (Ctrl+Shift+K), click **Data Script** and save:

```python
data.articles = frappe.db.get_all(
    "Docs Article",
    fields=["title", "slug", "published_on"],
    order_by="published_on desc",
    limit_page_length=20,
)
data.show_archive = bool(data.articles)
```

2. Check that the **Data Preview** shows the list; [Data script](../dynamic-content/data-script.md) covers the rest of what the script can do.

## Write the HTML block

1. Open **Insert** (Ctrl+Shift+I) and drag **Embed** from **Advanced** onto the canvas.
2. Double-click the block, or right-click it and choose **Edit HTML**, and replace the placeholder:

```html
<div class="archive">
  <h2>Archive</h2>
  {% if show_archive %}
  <ul>
    {% for article in articles %}
    <li>
      <a href="/docs-blog/{{ article.slug }}">{{ article.title }}</a>
      <small>{{ article.published_on }}</small>
    </li>
    {% endfor %}
  </ul>
  {% else %}
  <p>Nothing here yet.</p>
  {% endif %}
</div>
<style>
  .archive li { margin-bottom: 8px; }
  .archive small { margin-left: 8px; opacity: 0.6; }
</style>
```

3. Click **Save**, then **Publish**.

![The HTML dialog with the archive markup](images/jinja-in-html-1.webp)

*Every page data key is in scope by name, the same names the Data Preview shows.*

## Canvas versus published page

On the canvas the block prints the markup as written, tags included: the Jinja runs on the server, and the canvas is not a request. On the preview screen and on the published page the block is part of the page's single template, so the `{% for %}` unrolls, the `{% if %}` picks a branch and the placeholders hold values.

![The published page with the rendered archive list](images/jinja-in-html-2.webp)

*The `<style>` inside the block ships with it. Start every selector with the outer tag's class, `.archive`, so it cannot reach other blocks.*

Jinja's built-in filters are available, so `{{ article.title | upper }}` or `{{ article.title | tojson }}` work as usual. Everything the data script returns, including dates, arrives as it left the script; a date prints in ISO form unless the script formats it first.

:::caution[One template per page]
The whole page is rendered as one Jinja template, so a tag the block leaves open, `{% for %}` without `{% endfor %}`, fails the entire page rather than the block. Wrap literal braces you want printed in `{% raw %}` and `{% endraw %}`.
:::

## Frequently asked questions

**When should I use a collection instead?** When the repeated item needs to be designed on the canvas with the properties panel. An HTML block is a leaf, so its items are only editable as markup. See [Repeating content](../dynamic-content/collections.md).

**Can I bind the whole block to a key instead?** Yes. The **HTML** field in **HTML Options** takes a data key, which replaces the markup with a string from the script. Use Jinja when the shape is fixed and the data varies; use the key when the script builds the markup itself.

**Does the same work in the head HTML?** Yes, with the same page data, which is how [Add structured data with JSON-LD](structured-data.md) fills its script.

**Why does the canvas show a placeholder for an empty list?** The canvas never evaluates the `{% if %}`, so it shows both branches as text. Check the preview for the real result.
