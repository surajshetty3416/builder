---
title: "Add structured data with JSON-LD"
slug: "structured-data"
sidebar_position: 7
description: "A JSON-LD script in the page's head HTML, filled from page data with Jinja, validated with a rich results test."
---

Learn how to add a JSON-LD script to a page's head, fill it from page data with Jinja, and check that search engines can read it. The example describes the post page from [Create a blog listing and post pages](blog.md) as an Article.

## Add the script to the head HTML

1. Open the post page, click the gear icon in the toolbar and open **Code** under **Current Page**.
2. Paste this into **\<head\> HTML**. It saves as you type.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": {{ article.title | tojson }},
  "description": {{ article.excerpt | tojson }},
  "image": [{{ article.cover_image | tojson }}],
  "datePublished": "{{ article.published_on }}",
  "author": {"@type": "Person", "name": "June Ash"}
}
</script>
```

3. Click **Publish**.

![The Code pane of the page settings with the JSON-LD script in the head HTML editor](images/structured-data-1.webp)

*The site's own head HTML, from the Global group, is written before the page's, so a site-wide Organization script can sit next to a per-page Article.*

The [head HTML](../code/global-scripts.md) is rendered with the page data in scope, so every key your [data script](../dynamic-content/data-script.md) sets is available by name. The `tojson` filter quotes and escapes a string for you; use it for any value that comes from a record, and write plain quotes only around values you control, like the date. Output such as `&` in place of an ampersand is valid JSON.

## Validate the result

1. Open the published post and view its source with Ctrl+U. The script sits at the end of the head with the values filled in.
2. Paste the page's address into Google's rich results tool at https://search.google.com/test/rich-results, or into the Schema.org validator at https://validator.schema.org. Both accept the code itself when the site is not reachable from the internet yet.
3. Fix any missing required property the report names, republish, and run it again.

## Frequently asked questions

**What happens when the data script sets nothing?** An unset key renders as empty, which leaves invalid JSON. Wrap the script in `{% if article %}` and `{% endif %}` on a page that may load without a record, or make the data script redirect as the blog recipe does.

**Can I describe the listing page too?** Yes. Iterate with `{% for article in articles %}` inside an `ItemList` and put a comma after every item except the last with `{% if not loop.last %},{% endif %}`.

**Why not put the script in an HTML block?** It works, but the block lands among the page's blocks and gets a size on the canvas. The head is where crawlers expect it, and the head HTML has the same page data in scope. See [Use Jinja in an HTML block](jinja-in-html.md) for the body version.

**Does the script also appear in the preview?** Yes. Head HTML is rendered on every request, so the preview screen shows the same tags as the live page.
