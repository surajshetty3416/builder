---
title: "Users and invitations"
slug: "users"
sidebar_position: 5
description: "Invite a collaborator, roles Builder needs, pending invitations, and read-only sites."
---

Learn how to give someone else access to Builder on your site, what the invitation grants them, and what happens on a site that is temporarily read-only. Access is by invitation from the **Users** pane; there is nothing to configure on the invitee's side.

## Invite a user

1. Open **Settings** from the dashboard sidebar and click **Users**.
2. Click **Invite**.
3. Type one or more addresses under **Email addresses**, separated by commas.
4. Click **Send Invitation**. A toast confirms each address, and tells you if one was already invited, is already a member, or belongs to a disabled user.

![The Invite Users dialog](images/users-2.webp)

*One dialog, any number of addresses.*

Each address receives an email with a link that stays valid for three days. Accepting it creates the user if they are new, grants the Website Manager role, and opens the [dashboard](../pages-and-publishing/dashboard.md).

## Roles Builder needs

Builder opens for anyone who can write pages, which the Website Manager role grants: creating, editing, publishing and deleting pages, plus reading and changing site settings. System Managers have the same access and are marked **Admin** in the list. Both can invite; the invitee always gets Website Manager.

![The Users pane with the members list](images/users-1.webp)

*Members are every enabled user with either role; the row with the You badge is yours.*

## Pending invitations

Invitations not yet accepted are listed under **Pending Invites** above the members, with who sent them and when. **Resend** sends the email again, and the cross icon cancels the invitation after you confirm, which also emails the invitee. An invitation that is not accepted in time expires on its own.

## Read-only sites

While a site is being updated, for example during a migration on Frappe Cloud, it accepts no writes. The editor then shows the notice **Site is in read-only mode** with the message that editing is disabled, and every change you make is held back. Builder checks every ten seconds and, once the site is writable again, shows **Site is back online** and saves the draft you were working on.

## Frequently asked questions

**Can I remove a member here?** No. The pane lists and invites. To take access away, remove the Website Manager role from the user in the desk at `/app/user`, or disable the user.

**Can I give someone access to one page only?** No. Every member can open every page on the site.

**The invitee says the link does not work.** Invitations expire after three days, and a canceled one shows the same error. Send a new invitation with **Resend**, or invite the address again.

**Why is the list empty on my site?** It shows only enabled users of the system type with one of the two roles. The built-in Administrator account is never listed.
