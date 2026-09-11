---
title: "Set page metadata from a data script"
slug: "dynamic-metadata"
sidebar_position: 6
description: "Title, description and social image per record on a dynamic route, set from the data script, and how to check the result."
---

Learn how to give each record served by a [dynamic route](../dynamic-content/dynamic-routes.md) its own browser title, description and social image, set from the data script, and how to confirm the tags on the live page. The example continues the post page from [Create a blog listing and post pages](blog.md).

## Set the values in the data script

1. Open the post page, open **Code** (Ctrl+Shift+K) and click **Data Script**.
2. Inside the `if rows:` block, below the line that sets `data.title`, add a `metatags` dictionary, then click **Save**:

```python
    data.metatags = {
        "title": data.article.title,
        "description": data.article.excerpt,
        "image": data.article.cover_image,
    }
```

3. Check the **Data Preview**: `metatags` appears as a nested object with the three keys.

In a [data script](../dynamic-content/data-script.md), `data.title` only changes the `<title>` tag. The `title`, `description` and `image` meta tags come from `metatags`, which starts with the page's own [Meta](../pages-and-publishing/meta-and-seo.md) values and is updated with whatever the dictionary holds, so set both. Any other key you add becomes a meta tag too; a key starting with `og:` is written as a property, and `published_on` becomes `datePublished`. A relative image address such as `/files/cover.webp` is made absolute.

## Keep sensible defaults

1. Click the gear icon in the toolbar and open **Meta** under **Current Page**.
2. Fill **Description** and upload a **Meta Image** anyway. They serve the page whenever the script sets nothing, for example when a record has no cover.

![The head of the published post in view-source with line wrap on, showing the title, description and image tags filled from the record and their og and twitter copies](images/dynamic-metadata-1.webp)

*Frappe sets og:type to article unless the dictionary sets its own, and the card type to summary only when there is no image.*

## Check the live page

1. Click **Publish**.
2. Open a post and view its source with Ctrl+U in the browser.
3. In the head, find the `<title>`, the `title`, `description` and `image` meta tags and their `og:` and `twitter:` copies.
4. Change the record's excerpt and reload. A page with a data script is never served from the page cache, so the tags follow the record at once.

## Frequently asked questions

**Why does the link preview still show the page title?** Only `data.title` was set. Social networks read `og:title`, which comes from `metatags`, so add the dictionary as well.

**Can I set a canonical address per record?** Yes, but not from the script. Fill **Canonical URL** under **Meta** with a template such as `https://example.com/blog/{{ article.slug }}`; it is rendered with the page data.

**Why does the preview still show the old image?** The network cached it. Ask its sharing debugger to fetch the address again after you publish.

**Does this work on a page without a dynamic route?** Yes. Any data script can set `title` and `metatags`; a dynamic route is just where per-record values matter most.
