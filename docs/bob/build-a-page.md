---
title: "Build a page with Bob"
slug: "build-a-page"
sidebar_position: 3
description: "Write a prompt, improve it, watch the build, keep a partial result, cancel, and review the result on the canvas."
---

Learn how to build a page with Bob from a one-paragraph description, watch it appear on the canvas, and review the result before you publish. You will start on an empty page and end with a full page, a summary of what Bob did, and a way back.

## Before you start

A provider must be connected, see [Set up an AI provider](ai-provider.md). Create a new page from the dashboard so Bob has an empty page to work on; Bob works on the page you have open.

## 1. Open Bob

1. Press Ctrl+Shift+O or click the sparkle icon in the tab strip to open the **Bob AI** tab.
2. Click one of the three suggestions to prefill a complete brief you can edit, or skip them and write your own.

![The Bob AI tab on an empty page with three suggestions](images/build-a-page-1.webp)

*The suggestions change on every visit; on a page that already has content they suggest changes instead.*

## 2. Write the prompt

1. Type what the page is for: the name, what makes it distinct, the mood, and the sections you want.
2. Click the wand icon to have Bob sharpen the draft, then read and edit the result.
3. Pick a model from the picker under the prompt box.
4. Press Ctrl+Enter, or click the arrow, to send.

![A prompt for a dog-walking page typed into the prompt box](images/build-a-page-2.webp)

*A prompt that names the purpose, mood and sections goes straight to a build; a bare request such as "a dog-walking page" gets one card of questions first.*

:::tip[What a good prompt contains]
A name and what the page should get you (bookings, signups, orders), the mood in a few words, the sections in order, and any real details: the signature dish, the neighborhood, the founding year. Bob puts those details into the copy.
:::

## 3. Answer the card, if there is one

1. Step through the card with **Next** and **Back**: the name, colors with a suggested palette in each slot, a layout direction with three named options, and a few details.
2. Click the last button to start the build. A typed reply such as "the second one, but darker" is as valid as a click.

Bob asks only for what the prompt left open; a page that should match the rest of the site skips the style questions.

## 4. Watch the build

The top of the panel shows what Bob is doing, and a row appears for each step: thinking, setting a design token, searching for photos, building the page. During the build the page streams onto the canvas section by section and the canvas follows the newest part. The canvas does not accept edits until the build ends. To stop, click the square button in place of the send arrow; Bob keeps what it built so far and says so. When the page is complete, Bob looks at it, fixes obvious breakage, and writes a short summary.

![The canvas mid-build with the panel showing Building the page](images/build-a-page-4.webp)

*What has streamed so far is a preview; the finished page replaces it and is saved as the draft by the server, not by autosave.*

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/bob/clips/build-a-page-1.mp4" controls muted loop playsinline></video>

*Streamed blocks redraw at most five times a second.*

## 5. Review the result

1. Read the summary; the rows above it show what each step did.
2. Click any block on the canvas to keep editing by hand, as on any other page.
3. Check the page title and route in the toolbar; Bob names the page after the brand and sets a route to match.
4. Click **Revert** under the reply if the build missed, or send a follow-up change instead.

![A finished build in the Bob AI tab with its steps, summary and Revert](images/build-a-page-3.webp)

*Every step shows its time; the activity icon at the right of the reply opens a breakdown of the turn.*

Nothing is live yet. Preview the draft with the play icon and click **Publish** when it is ready, as in [Preview and publish](../pages-and-publishing/preview-and-publish.md).

## Frequently asked questions

**Bob stopped and said it hit its step limit.** A very large build can run out of steps in one turn. Reply "continue" and Bob picks up where it left off.

**Can I give Bob a screenshot of a design?** Yes, with a model that accepts images (the eye icon in the model picker). Paste or drop an image up to 5 MB onto the prompt box; Bob treats it as the approved direction and asks only about content.

**Can Bob build the About page in the same session?** No. Bob builds one page at a time. Create the next page, open Bob there, and ask for a page that matches this one; Bob reads it as the reference.
