---
title: "Approvals, sessions and revert"
slug: "approvals-and-revert"
sidebar_position: 5
description: "Confirm sensitive changes, switch and delete sessions, revert to any message, and what Bob remembers."
---

Learn how to answer Bob when a change needs your OK, keep several sessions on one page, and revert an edit you do not want. The three live in the **Bob AI** tab: the approval as a card in the reply, sessions at the top of the panel, and revert under any reply that changed the page.

## Answer a Needs your OK card

Five changes reach beyond the open page, and Bob proposes them instead of making them: creating a place to store data, adding sample records to it, connecting a form so its submissions are stored, adding code that loads on every page, and making a route the site's home page. Each arrives as a card headed **Needs your OK** that says in plain words what will be stored or changed.

1. Read the card; the button names the action, for example **Connect form**, **Create it** or **Set home page**.
2. Click the button to apply it, or **Skip** to leave things as they are.
3. Wait while Bob records the outcome as a message and carries on with what it was doing.

![An approval card asking to create a place to store dog-walker bookings](images/approvals-and-revert-1.webp)

*Applying a card needs write access to site settings; the card stays answerable only while it is the last message.*

## Start, switch and delete sessions

A session belongs to one page and to you. Opening a page reopens the session you last used on it.

1. Click the plus icon (**New chat**) to start a fresh session; an empty one you never used is reused rather than added.
2. Click the clock icon to list this page's sessions by their first prompt, with a check on the current one, and click a title to switch.
3. Choose **Delete current chat** from the same menu and click **Confirm** to remove the session and its messages. The page is untouched.

![The session menu with two sessions and Delete current chat](images/approvals-and-revert-2.webp)

*A build started in one session keeps drawing on the canvas if you switch to another; the canvas is shared by the page.*

## Revert an edit

Before every turn that changes the page, Builder saves a version labeled **Before AI edit**. That version powers the **Revert** link under the reply.

1. Click **Revert** under the reply you want to take back.
2. Read the dialog and click **Confirm**.

![The dialog shown before a revert](images/approvals-and-revert-3.webp)

*The live page is not part of this; it changes only when you publish.*

The page's blocks, data script and page scripts return to the version saved before that turn, and the message and everything after it leave the session. Builder keeps the ten most recent of these versions per page, and they stay out of the Version History list, which lists only published and hand-saved versions. See [Version history](../pages-and-publishing/version-history.md).

## What Bob remembers within a session

Each request carries the last ten turns of its session, so "make it darker" after "add a pricing section" refers to that section. The outcome of an approval stays in that history; cancelled and failed turns are left out. An image you attached is shown again to a model that accepts images on the next turns. A new session starts from the page itself, not from earlier sessions.

## Frequently asked questions

**The card has no buttons.** A card is answerable only while it is the last message. Ask again and a fresh card arrives, or start a new session.

**Can I revert a revert?** No. The version restored by a revert is the one saved before that turn, and later versions from that session are gone with the messages. Make a version by hand from the publish menu before a large experiment.

**Do other people see my sessions?** No. The session list shows the sessions of the logged-in user on this page. A session started by someone else is not listed and cannot be opened.

**Why is Revert missing under a reply?** That turn changed nothing on the page, or it was a question.
