---
title: "Best practices"
slug: "best-practices"
sidebar_position: 13
description: "Habits that keep a site maintainable: design on desktop then override down, tokens before literal values, components for anything repeated, folders and naming, one data script per page, versions before big changes."
---

After this page you can decide, for each choice the editor leaves to you, which option keeps a site easy to change a year from now.

## Design on desktop, then override down

Desktop is the base every other breakpoint inherits from: tablet stores only what you changed on tablet, mobile only what you changed on mobile, and a value set on a narrow breakpoint never travels up. Build each section at the desktop width, then switch to tablet and mobile and change the few properties that need it, usually a direction, a column count and a font size. A page built mobile-first ends up with every property stored twice. See [Responsive design](../styling/responsive.md).

## Tokens before literal values

A color, font or dimension typed into a field lives on that one block. A design token lives on the site, and a block that uses it stores the reference rather than the value. Two things follow. A retheme is one edit in the token manager, and no page needs republishing because live pages read the tokens from a shared stylesheet. And dark mode comes for free: a token's dark value is written under the dark color scheme, so blocks that use tokens switch by themselves while literal values stay put. Reach for a token the second time you type the same value. See [Design tokens](../styling/design-tokens.md) and [Light and dark mode](../styling/dark-mode.md).

## Components for anything repeated

A block template is copied into the page and forgotten; a component stays linked, so an edit lands on every page that uses it. Save a navbar, footer, pricing card or signup box as a component the moment it appears on a second page. Keep instance overrides to text and props; a pile of style overrides means the component wants a prop, or a second component. See [Components](../components/overview.md).

## Folders and names

Put a site's pages in folders by purpose, and name blocks as you build. A block's name is what the Layers tab shows, what the canvas labels a selection with, and what you will search for in six months; `Section · Pricing` beats `container`. The route matters too: set it before the first publish, since links and search engines learn it. See [Folders](../pages-and-publishing/folders.md) and [Page settings](../pages-and-publishing/page-settings.md).

## One data script per page

Everything a page fetches belongs in its data script, which runs once on the server before the page renders. Blocks then bind to keys of page data, and the canvas shows real records while you design. Splitting fetches across HTML blocks and client scripts means visitors wait for several requests and the editor shows nothing. Give a component its own data script only when it must work on pages that know nothing about its data. See [Data scripts](../dynamic-content/data-script.md).

## Save a version before big changes

Builder saves a version on every publish and keeps the 25 most recent; a version you save by hand is never dropped. Before you restructure a page, rewrite its data script or hand it to Bob, save one with a name that says why. Restoring replaces the draft only, so you can look at an old version and come back without touching the live page. See [Version history](../pages-and-publishing/version-history.md).

## Where to go next

[How Builder thinks](../getting-started/concepts.md) explains the ideas these habits lean on. The recipes before this page each apply a few of them; [Build a landing page from scratch](landing-page.md) is a good place to practice tokens and components together.
