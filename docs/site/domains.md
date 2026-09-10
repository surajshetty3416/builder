---
title: "Custom domains"
slug: "domains"
sidebar_position: 2
description: "Add a domain on Frappe Cloud, DNS records, verification status, and primary domain."
---

Learn how to serve your site at your own domain, so visitors reach it at `www.example.com` instead of the address your site was created with. On Frappe Cloud the **Domains** pane does the whole job; on a self-hosted site the domain is set up on the server instead.

## On Frappe Cloud

1. Open **Settings** from the dashboard sidebar and click **Domains**.
2. Type the domain under **Enter your domain**. Builder then shows the DNS record to create: a CNAME to your site's current address for a subdomain, or an A record to the server address for a root domain, each with a copy icon.
3. Create that record at your DNS provider and wait for it to propagate.
4. Click **Add Domain**. Builder checks the record first and stops with **Domain verification failed** if it is not visible yet; otherwise the domain joins the list.

![The Domains pane with the record to create](images/domains-1.webp)

*This site is self-hosted, so the A record value stays at loading; on Frappe Cloud it shows the server address.*

A new domain is listed as Pending or In Progress while Frappe Cloud issues its certificate, and the list refreshes every five seconds until it settles. A domain that ends up Broken shows the reason under its name, such as a CNAME pointing to the wrong destination or no record found at all, and **Retry** in its menu runs the setup again once you have fixed the record.

## Primary domain and redirects

Every listed domain answers with the same site. The menu on an active domain offers:

- **Set as Primary** makes it the site's own address, the one Builder uses in links and previews. It gets a **Primary** badge and cannot be removed while primary.
- **Redirect to Primary** sends visitors of this domain to the primary one, so search engines see a single address. The list marks it with **Redirects to primary**; **Disable Redirect** turns it off again.
- **Remove Domain** detaches the domain.

## On a self-hosted site

The pane only appears when the site runs in developer mode, and every action in it calls Frappe Cloud, so it cannot attach a domain to a server you run yourself. Point the domain at your server in DNS, then add it to the site with `bench setup add-domain` and configure the web server and certificate. The Frappe Framework documentation at https://docs.frappe.io/framework covers the server side.

## Frequently asked questions

**CNAME or A record?** Use a CNAME for a subdomain such as `www` or `shop`, because it follows the server if its address changes. A root domain such as `example.com` cannot carry a CNAME at most providers, so it takes an A record with `@` as the host name.

**How long does verification take?** As long as your DNS provider takes to publish the record, usually minutes but sometimes hours. Builder checks at the moment you click **Add Domain**, so try again later rather than removing the domain.

**Can I attach more than one domain?** Yes. Each domain is verified and listed on its own. Pick one as primary and redirect the others to it.

**Does a custom domain change my routes?** No. Pages keep their routes; only the part before the first slash changes.
