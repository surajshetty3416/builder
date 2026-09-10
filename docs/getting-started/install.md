---
title: "Install and set up"
slug: "install"
sidebar_position: 2
description: "Get a site with Builder installed on Frappe Cloud or your own server, then open the editor."
---

Learn how to get a site with Builder installed, log in for the first time, and find the editor.

## Choose where Builder runs

- **Frappe Cloud** is the managed option. Sign up at [frappecloud.com/builder/signup](https://frappecloud.com/builder/signup) and a site with Builder is created for you, with backups, SSL and updates handled. Custom domains are added from the site's Frappe Cloud dashboard, see [Custom domains](../site/domains.md).
- **Self-hosting** gives you a production site on your own server in about five minutes with the easy install script.
- **A development bench** is for contributors and for developers who want to ship Builder pages inside their own Frappe app.

:::note[Frappe Cloud detail]
Plans, regions, backups and site management are documented on [Frappe Cloud](https://docs.frappe.io/cloud). These docs only cover what happens inside Builder.
:::

## Self-host with the easy install script

1. Download the script on a Linux server with Docker installed.

```bash
wget https://frappe.io/easy-install.py
```

2. Deploy a site with the Builder image, replacing the email and the site name.

```bash
python3 ./easy-install.py deploy \
    --project=builder_prod_setup \
    --email=email@example.com \
    --image=ghcr.io/frappe/builder \
    --version=stable \
    --app=builder \
    --sitename subdomain.domain.tld
```

3. Wait for the script to finish, then open the site name in a browser and log in with the Administrator password it printed.

## Install on an existing bench

1. Fetch the app and install it on a site.

```bash
bench get-app builder
bench --site yoursite.localhost install-app builder
```

2. Run the bench and open the site.

```bash
bench start
```

Builder works with Frappe version 15 and later.

## Log in and open the editor

1. Log in with the **Administrator** account or any user who has the **Website Manager** role.
2. On a site with more than one app, the apps screen lists **Builder**. Click it to open the editor.
3. Alternatively, open `/builder` on your site URL directly, for example `https://yoursite.frappe.cloud/builder`.

![The apps screen after login with Builder and Framework tiles](images/install-1.webp)

*The apps screen. Builder opens the page dashboard; Framework opens the desk.*

The first screen is the dashboard, which lists every page on the site. [A tour of the editor](editor-tour.md) walks through it and the editor behind it.

## Frequently asked questions

**Which users can open Builder?** Any user with the Website Manager role, which Administrator has by default. Add collaborators from **Settings** > **Users** inside Builder, see [Users and invitations](../site/users.md).

**Where are pages stored?** Every page is a Builder Page document on your site, so backups, permissions and the REST API work as they do for any Frappe doctype.

**Can I run Builder next to ERPNext or another app?** Yes. Builder installs alongside any Frappe app, and published pages are served from the same site under the routes you choose.
