---
title: "Meta and SEO"
slug: "meta-and-seo"
sidebar_position: 6
description: "Title, description, meta image, canonical URL, and per-page indexing."
---

Learn how to set what search engines and link previews read for a page: its title, description, image, canonical address and whether it should be indexed at all. Everything here saves as you type and applies to the live page immediately, without a publish.

## Set the title, description and image

1. In the editor, click the gear icon in the toolbar and choose **Meta** under **Current Page**.
2. Check **Title**. It is the page title from General, so change it there or here.
3. Write a **Description** of one or two sentences. Search results and link previews show it under the title.
4. Click **Upload** next to **Meta Image** and pick a wide image, ideally 1200 by 630 pixels, that reads well as a small thumbnail.
5. Watch the **Social Preview** card on the right update as you go.

![The Meta pane with the Social Preview card](images/meta-and-seo-1.webp)

*Without a meta image the preview falls back to the screenshot Builder renders on publish, and the description falls back to the title.*

Builder writes these three values as the page's `title`, `description` and `image` meta tags. Frappe then repeats them as `og:title`, `og:description`, `og:image` and the matching `twitter:` tags, and sets `twitter:card` to `summary_large_image` when an image exists. A data script can override any of them by returning a `metatags` dictionary in its page data. See [Data script](../dynamic-content/data-script.md).

## Point search engines at one address

1. Leave **Canonical URL** empty for a normal page. Builder emits the page's own address, or the site root for the home page.
2. Fill it with a full address such as `https://example.com/pricing` when the same content lives at more than one route, or when a campaign page mirrors a page on another site.
3. Set **Language** to a code such as `en` or `de` if this page is written in a language other than the site's default.

## Keep a page out of search results

1. Open **General** under **Current Page**.
2. Turn on **Disable Indexing**.

![The Protected Page and Disable Indexing switches](images/meta-and-seo-2.webp)

*The switch adds a robots meta tag with noindex and nofollow; the page stays reachable by anyone who has the link.*

Use it for thank-you pages, drafts you share by link, and campaign variants. If the whole site should stay private, rules in **Global**, **Robots** and a [protected page](../dynamic-content/protected-pages.md) are stronger tools; see [Robots and indexing](../site/robots-indexing.md).

## Add tags Builder has no field for

1. Open **Code** under **Current Page**.
2. Paste extra tags into **\<head\> HTML**, for example a verification tag or an `hreflang` link.

The HTML is appended at the end of the head on every render, so it can sit alongside the tags Builder generates. See [Global scripts and styles](../code/global-scripts.md) for what else belongs there, and [Add structured data with JSON-LD](../recipes/structured-data.md) for a worked example.

## Frequently asked questions

**Why does my link preview show an old image?** Social networks cache previews aggressively. Upload the new meta image, then ask the network's debugger to fetch the address again.

**Does the meta image change the dashboard card?** Yes. The dashboard prefers the meta image over the generated preview, so it is also the quickest way to give a page a recognizable thumbnail.

**Does unpublishing a page remove it from search results?** Only over time. The route starts returning a 404, and search engines drop it once they recrawl. Turn on **Disable Indexing** before the page goes live if it should never be listed.

**Where do the site-wide tags live?** The favicon and the global head HTML are under **Global**, **General** and **Global**, **Code** in the same dialog. See [Site settings](../site/site-settings.md).
