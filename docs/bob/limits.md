---
title: "What Bob will not do"
slug: "limits"
sidebar_position: 6
description: "Boundaries, known limits, and how to phrase requests it handles well."
---

After this page you will be able to tell which requests Bob declines or hands back to you, and how to phrase the ones it handles well.

## One page, one turn at a time

Bob edits the page you have open and no other. It reads the rest of the site freely, but a request for a second page or a whole site gets a plain answer: Bob builds one page at a time, and you create the next page and ask there. One request runs per session at a time; sending another while one is running answers "Another AI request is still processing. Please wait." A single turn also has a step limit. A very large change can hit it, in which case Bob says so and stops with the work half done; reply "continue" to resume.

## Builder pages, not code

What Bob produces is a page of Builder blocks with page scripts where they are wanted. It does not write a React, Vue or Tailwind codebase, cannot install a JavaScript library, and says so in one sentence before building the same design with Builder blocks. External sites are source material for layout, copy and tone; Bob reads them but cannot clone or edit them.

## Nothing site-wide without your OK

Bob never publishes. Creating a place to store data, adding sample records, connecting a form, code that loads on every page, and the site's home page all wait for a **Needs your OK** card. Everything Bob reads, it reads with your login's access, so it cannot see records you cannot open.

## No invented facts, no unasked motion

For a real business or person, Bob does not make up an address, hours, prices or a story. It researches on the web, reads a page you point at, or writes neutral copy and asks. Pages are built still: no scroll reveals or animation unless you ask, and a page that matches an animated site inherits that site's scripts. A photo of a real subject comes from a stock library or from you; Bob will not draw one.

## Known limits

- Bob cannot run your page. It looks at a still image of it to fix broken layout, so a script's behavior is confirmed by you in the preview, not by Bob.
- An image you paste must be under 5 MB, and only a model with the eye icon in the picker accepts it.
- Revert covers the ten most recent Bob edits on a page.
- Cancelling stops the turn at its next step and keeps what was built so far; an unfinished page may need a follow-up request or a revert.
- Bob reuses color and font design tokens. Spacing and sizes are written as plain values on the block, so a dimension token is never applied by Bob.
- Every turn is a call to your provider on your account. Long builds take a minute or more; cancelling closes the request so the provider stops generating.

## Phrasing requests Bob handles well

State the goal and the specifics. "Build a page for Forno, a wood-fired pizzeria in Anjuna: rustic and warm, with a hero, the menu, a gallery and a visit section with hours" needs no questions; "a pizzeria" gets a card first. For edits, one change per message, and attach the block you mean when the page has several like it. Name the reference: "match the About page". Say "every" when you mean all of them: "make every heading dark green". Give the route you want for a new detail page. Hand Bob the real details, the signature dish or the founding year, and they appear in the copy. If you want movement, ask for it.

## Where to go next

Set up a provider in [Set up an AI provider](ai-provider.md), or see how approvals and revert protect the site in [Approvals, sessions and revert](approvals-and-revert.md). If Bob does not answer at all, start with [Troubleshooting](../help/troubleshooting.md).
