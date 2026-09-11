---
title: "Meet Bob"
slug: "meet-bob"
sidebar_position: 1
description: "What Bob can build and edit, how it grounds itself in your site, what it reads with your permissions, and what it asks before doing."
---

After this page you will be able to say what Bob can build and change, where it gets its idea of your site's look, and which changes it asks you about before making them.

## Bob works on the page you have open

Bob builds and edits pages in the **Bob AI** tab of the left panel (Ctrl+Shift+O). You describe a page or a change in plain language; Bob edits the draft of the page you have open, and the canvas updates while it works. Each page keeps its own sessions, so a request always refers to the page in front of you. Bob runs on a model from a provider you connect once for the whole site, as described in [Set up an AI provider](ai-provider.md).

![The editor with the Bob AI tab open beside a Fetch page Bob has edited](images/meet-bob-1.webp)

*Each reply lists the steps Bob took and how long each one took; Revert returns the page to before that edit.*

## What it can build and edit

From a description, Bob builds a complete page: sections, copy, photos from stock libraries, colors and fonts saved as design tokens. On a page that exists, it makes targeted changes to one block (a color, a font size, the text, a moved section) or the same change to every matching block (translate the page, round every button). It writes page scripts for interaction, sets the page title, route and meta description, turns a section into a component, and embeds components the site already has.

For dynamic content, Bob looks for records on your site, writes the data script that loads them, and binds a collection to the result. When a form should keep what visitors type, it creates a place to store the submissions and the script that sends them there. For facts it must not invent, it reads a web page you point at or researches on the web and uses what it finds.

## How it grounds itself in your site

The site is Bob's reference. When you ask for a new page on a site that already has designed pages, Bob reads them first (fonts, colors, spacing rhythm, shared components) and builds to match, without asking about style. Name a page ("match the About page") and it reuses that page's exact values. It reuses existing design tokens and components rather than inventing new ones.

You add to that reference by attaching things: select blocks on the canvas and attach them so a request is about those blocks, or paste an image of a design when your model accepts images. Bob asks questions only when something is missing and a wrong guess would be costly, and it asks everything it needs in one card.

## What it reads with your access

Everything Bob reads on the server, it reads as you. Pages, records, settings and design tokens are visible to Bob exactly when they are visible to your login, and never otherwise. Using the **Bob AI** tab needs write access to pages, the same as editing them by hand.

## What it asks before doing

Most edits apply to the draft as Bob makes them, and Builder saves a version labeled **Before AI edit** first so every edit has a **Revert**. A few changes reach beyond the page, and for those Bob stops and shows a card headed **Needs your OK**: creating a place to store data, adding sample records, connecting a form, adding code that loads on every page, and making a route the site's home page. Nothing in that list happens until you click the card's button. Bob never publishes; the live page changes only when you click **Publish**. See [Approvals, sessions and revert](approvals-and-revert.md).

## Where to go next

Connect a provider in [Set up an AI provider](ai-provider.md), then follow [Build a page with Bob](build-a-page.md) for a first build, or read [What Bob will not do](limits.md) to see the edges before you start.
