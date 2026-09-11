---
title: "Protected pages and login"
slug: "protected-pages"
sidebar_position: 7
description: "Require login, redirect guests from a data script, and show different content per role."
---

Learn how to require a login for a page, send guests somewhere else from the data script, and show different content to different users. The first needs a switch; the other two need a few lines of Python.

## Require a login

1. Open the page in the editor and click the gear icon to open **Settings**.
2. Under **General**, turn on **Protected Page**.
3. [Publish](../pages-and-publishing/preview-and-publish.md) the page if it is not published yet. The toolbar shows a shield next to the title, the dashboard card shows the same shield, and **Status** reads **Published with limited access**.

![The Protected Page and Disable Indexing switches in page settings](images/protected-pages-1.webp)

*The switch is disabled on the home page, which must stay open to everyone.*

A guest who opens the route gets a 403 response with the message "Please log in to view this page." and a **Login** button. The button carries the route along, so after logging in the visitor lands on the page they asked for. The check happens before the page renders, so the data script never runs for a guest.

## Know who is looking

Inside the [data script](data-script.md), `frappe.session.user` is the visitor's user id, or `Guest` when nobody is logged in:

```python
data.is_guest = frappe.session.user == "Guest"
if not data.is_guest:
    data.user = frappe.get_doc("User", frappe.session.user)
```

Bind a heading to `user.full_name`, and use `is_guest` as the **Condition** on a sign-in prompt so it only shows to guests. See [Binding blocks to data](binding-data.md) for visibility conditions.

## Redirect guests instead of blocking them

A protected page answers a guest with the framework's 403 page. To keep control of the experience, leave **Protected Page** off and redirect from the script:

```python
if frappe.session.user == "Guest":
    redirect("/login?redirect-to=/members")
data.user = frappe.get_doc("User", frappe.session.user)
```

Any address works as the target, an open teaser page or a signup page as much as the login screen. The redirect is a 302 unless you pass a second value.

## Show content per role

The roles a user holds sit on the `roles` child table of the `User` document:

```python
user = frappe.get_doc("User", frappe.session.user)
data.roles = [row.role for row in user.roles]
data.is_manager = "Website Manager" in data.roles
```

Use `is_manager` as a **Condition** to show an edit link, or branch in the script and fetch a different list for each role. A guest holds only the `Guest` role, so the same code handles both cases.

## Keep it out of search engines

A 403 already stops crawlers from reading a protected page, but its address can still be listed. Turn on **Disable Indexing**, right below **Protected Page**, to add a `noindex, nofollow` robots tag to the page. For rules that cover the whole site, see [Robots and indexing](../site/robots-indexing.md).

## Frequently asked questions

**Does Protected Page hide the page from the dashboard?** No. It only affects visitors. Anyone who can open the editor still sees and edits the page.

**Can I protect a whole folder or the whole site?** Not with one switch; the setting is per page. Turn it on for each page, or check `frappe.session.user` in a shared data script.

**Can I limit a page to one role?** Not with the switch, which only distinguishes guests from logged-in users. Read the roles in the data script as above and `redirect` anyone who lacks the role.

**Why does a logged-in user still get "Not Permitted"?** The page is not published, or the request hit a cached 403 in the browser. Publish the page and reload with the cache bypassed.
