---
title: "Working with others"
slug: "collaboration"
sidebar_position: 7
description: "Who else is on the page, following a build, and the read-only notice."
---

Learn how to share a site with other members without losing each other's work: seeing who has a page open, letting the dashboard keep itself current, and understanding how autosave and versions behave when two people edit. Invite people first; see [Users and invitations](users.md).

## See who is on the page

When another member has the same page open in the editor, their avatar appears in the toolbar, ringed in orange, next to the page title. Hover it to read their names; with more than two people the tooltip shortens to the first two and a count. Your own avatar is never shown. The avatars disappear as soon as they leave the page.

## Keep the dashboard current

The dashboard listens for changes to pages. When someone else creates, renames, moves or deletes a page, your list refreshes on its own, so what you see is what the site holds right now.

## Edit the same page

Builder does not lock a page, and it does not merge edits. Each editor autosaves its own draft a moment after every change, and the last save wins. Two people editing the same page at the same time will therefore overwrite each other, so treat the avatars as a signal to wait, or to split the work by page.

Publishing saves a version, and **Version History** in the arrow menu next to **Publish** lets you restore any of them. Save a version by hand before a risky edit if someone else has the page open. See [Version history](../pages-and-publishing/version-history.md).

## The read-only notice

While the site is being updated it accepts no writes. The editor shows **Site is in read-only mode**, with the message that editing is disabled, and holds your changes. Builder checks every ten seconds; when the site is writable again it shows **Site is back online** and saves the draft you were working on. See [Users and invitations](users.md).

## Frequently asked questions

**Can two people work on one site at once?** Yes, on different pages. Components and design tokens are shared, so an edit to either shows up for everyone on the next load.

**Can I watch Bob build a page for someone else?** No. Bob's progress streams only to the person who asked. Open the page once the build is done to see the result.

**Someone overwrote my changes. Can I get them back?** If a version was saved, restore it from **Version History**. Autosaved drafts between versions are not kept.

**Does the read-only notice mean someone else is editing?** No. It means the site itself cannot accept writes, usually during an update, and it clears on its own.
