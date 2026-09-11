---
title: "Version history"
slug: "version-history"
sidebar_position: 3
description: "Save a named version, restore one as the draft, and how Bob's revert uses versions."
---

Learn how to save a version of a page by hand, look at older versions without touching your work, and restore one as the draft when an edit went wrong. A version is a saved copy of the page's blocks and data script; Builder makes one on every publish, you can make one at will, and [Bob](../bob/meet-bob.md) makes one before each edit.

## Open Version History

1. In the editor, click the arrow next to **Publish** and choose **Version History**. The panel replaces the properties panel.
2. Read the list from the top: **Current version** is your draft, then every saved version, newest first.
3. Click the back chevron at the top of the panel to return to the properties panel.

![The Version History panel with a draft, two publish versions and a named version](images/version-history-1.webp)

*A green dot is a version made by publishing, a blue dot one you saved by hand; the avatar shows who made it.*

A version made by publishing is labeled **Publish**. Builder keeps the 25 most recent per page and drops older ones; versions you save by hand are never dropped. A page published before version history existed shows one extra entry, **Published version**, whose second line reads **Currently live** or the time of that publish. It stands for the live page until the next publish, and restoring it discards the draft in favor of what visitors see.

## Save a version by hand

1. Click the bookmark icon at the top of the panel.
2. Type a name such as `Before the redesign`, or leave the field empty to label the version by its time.
3. Click **Save** or press Enter. The toast **Version saved** confirms it.

![The name field for a new version](images/version-history-2.webp)

*The version captures the draft if there is one, otherwise the live page.*

Save one before a risky change such as a big layout move or handing the page to Bob.

## Look at a version

1. Click any version in the list. The canvas swaps to that version and the toolbar shows **Read Only**.
2. Scroll and zoom as usual to inspect it; nothing you do here is saved.
3. Click **Current version** or close the panel to return to your draft.

![A version previewed on the canvas in read-only mode](images/version-history-3.webp)

*The toast at the bottom stays until you leave the preview.*

## Restore a version

1. Hover the version and click the restore icon at the right of its row.
2. Read the confirmation: the version becomes your current draft, and the live page does not change until you publish.
3. Click **Confirm**. The canvas loads the version as your draft and shows **Version restored**.

Restoring replaces the draft's blocks and data script with the version's. The draft you had a second ago is gone unless you saved it first, so when in doubt save a version before you restore. Page settings, meta tags and page scripts are not part of a version and stay as they are. Publish afterwards to make it live, or keep editing.

## Bob's versions

Before every edit Bob makes, Builder saves a version labeled **Before AI edit**. These stay out of the Version History list; they power the **Revert** button on each of Bob's messages in the **Bob AI** tab, which restores the page to that version and removes the message and everything after it. Builder keeps the 10 most recent per page. See [Approvals, sessions and revert](../bob/approvals-and-revert.md).

## Frequently asked questions

**Does restoring publish the page?** No. Restoring only rewrites the draft. Click **Publish Changes** when you are happy with it, or restore something else.

**Where did my versions go after I deleted a page?** Versions belong to their page and are deleted with it.

**Does a version include a component's design?** Yes. A version pins the [component](../components/overview.md) versions the page used at the time, so restoring brings back their old look on that page, and warns you if a component was deleted since.
