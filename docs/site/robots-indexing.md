---
title: "Robots and indexing"
slug: "robots-indexing"
sidebar_position: 4
description: "robots.txt, disable indexing per site or page, and what a protected page tells crawlers."
---

Learn how to decide what search engines may crawl and list on your site: the rules in robots.txt for the whole site, a switch for one page, and what a crawler gets from a protected page. Builder also publishes a sitemap without any setup.

## Edit robots.txt

1. Open **Settings** from the dashboard sidebar and click **Robots**.
2. Type the rules in the editor, for example `User-agent: *` on one line and `Disallow: /drafts/` on the next.
3. Click **Save**. Unlike the other panes, this one does not save as you type.

![The Robots pane](images/robots-indexing-1.webp)

*The file is empty on a new site, which allows everything. It is served at /robots.txt.*

The framework serves whatever you save here at `/robots.txt`. To keep a whole site out of search engines, for example a staging copy, save `User-agent: *` and `Disallow: /`. The link under the editor opens the MDN guide to the syntax.

## Disable indexing for one page

1. Open the page in the editor and click the gear icon in the toolbar.
2. Under **General**, turn on **Disable Indexing**.

![The Protected Page and Disable Indexing switches](images/robots-indexing-2.webp)

*Both switches sit in page settings, so they apply to this page only.*

The page then carries `<meta name="robots" content="noindex, nofollow">`, which asks search engines not to list it or follow its links. The page stays reachable by anyone with the link. There is no site-wide version of this switch; use robots.txt for that.

## What a protected page tells crawlers

A [protected page](../dynamic-content/protected-pages.md) answers a visitor who is not logged in, crawlers included, with a 403 status and the framework's Not Permitted page: a message asking them to log in and a **Login** button, none of the page's content. That response carries no robots tag, so the address itself may still be listed if it is linked from elsewhere. Turn on **Disable Indexing** as well when even the address should stay out of results.

## The sitemap

The framework serves `/sitemap.xml` listing every published page that has a fixed route, with the date it was last modified. Pages with a [dynamic route](../dynamic-content/dynamic-routes.md), unpublished pages and routes that robots.txt disallows are left out. **Disable Indexing** does not remove a page from the sitemap; the robots tag on the page does that job when the crawler arrives. The list is cached for six hours, so a newly published page can take that long to appear.

## Frequently asked questions

**How do I hide the site during a rebuild?** Save `User-agent: *` and `Disallow: /` under **Robots**, and remove it when you publish for real. Pages that must never be listed get **Disable Indexing** on top, because a disallow rule only stops crawling, not listing an address other sites link to.

**Does unpublishing remove a page from search results?** Over time. The route returns a 404 and search engines drop it once they recrawl.

**Can I set a canonical address?** Yes, per page under **Meta**, **Canonical URL**. See [Meta and SEO](../pages-and-publishing/meta-and-seo.md).

**Where do I submit the sitemap?** Give search consoles the address `https://your-domain/sitemap.xml`. Nothing needs to be generated.
