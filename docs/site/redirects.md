---
title: "Redirects"
slug: "redirects"
sidebar_position: 3
description: "Source and target, status codes, forwarding query parameters, and migrating old URLs."
---

Learn how to send visitors from an old address to a new one, so links that were shared, bookmarked or indexed keep working after you rename a route or move a page. A redirect is a rule with a source and a target; whenever a request matches the source, the site answers with the target instead of a page.

## Add a redirect

1. Open **Settings** from the dashboard sidebar and click **Redirects**.
2. Click **Add Redirect**.
3. Type the old address under **Source**, such as `/old-page`, and the new one under **Target**, such as `/new-page` or a full address on another site.
4. Click **Add Redirect** to save. The rule takes effect at once.

![The Add Redirect dialog with its Advanced options open](images/redirects-2.webp)

*The three examples at the bottom cover an exact address, an external URL and a regular expression.*

## Status codes and query parameters

Open **Advanced** in the dialog for two more settings:

- **Redirect status** is the HTTP status the site answers with. **301 - Moved Permanently** is the default and tells search engines to replace the old address with the new one. Pick **302 - Found (Temporary)** or **307 - Temporary Redirect** for a redirect you will remove again, and **308 - Permanent Redirect** when the request method must be preserved.
- **Forward query parameters** appends the original query string to the target, so `/old?ref=mail` lands on `/new?ref=mail`. Off by default.

The list marks a rule that uses either option with a small badge after its target.

## Match with a pattern

The source is a regular expression matched against the whole address after the domain, without its leading and trailing slashes, and matching is case sensitive. Capture groups carry over to the target with `\1`, `\2` and so on, so `/blog/(.*)` to `/news/\1` moves a whole section at once. The pane colors the pattern characters in the source and the back-references in the target so you can see them at a glance.

![The Redirects pane listing a rule](images/redirects-1.webp)

*Rules are tried from the top; the first source that matches wins.*

## Edit, find and delete

Click a row to change it, and use **Search redirects** to filter a long list by source or target. The trash icon at the end of a row deletes the rule after you confirm.

## Migrate old URLs

When you move a site to Builder, list the addresses that already have traffic, add a 301 for each one that changes, and keep the list until the old addresses stop appearing in [Analytics](analytics.md) under **Top Pages**. Renaming a route inside Builder does not add a redirect for you, so add one whenever a published route changes.

## Frequently asked questions

**Does a redirect need a page at the source?** No. The source is just an address. If a page exists there, the redirect wins and the page is no longer reachable.

**Can I redirect to another site?** Yes. Put the full address in **Target**, such as `https://example.com/docs`.

**The old address still redirects after I deleted the rule.** Resolved redirects are cached, so a deleted rule can keep answering for a short while. Wait a few minutes and try again with a fresh browser tab.

**Where are redirects stored?** In the framework's Website Settings, as Route Redirects. Rules added there, or by an installed app, appear and work the same way.
