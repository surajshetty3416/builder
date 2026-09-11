---
title: "Show data from an external API"
slug: "external-api"
sidebar_position: 10
description: "Fetch JSON from an external service in the data script, cache it, bind it to blocks, and handle failures."
---

Learn how to fetch JSON from another service in the [data script](../dynamic-content/data-script.md), bind the values to blocks, and keep the page rendering when the service does not answer. The example reads a repository from GitHub's API, which needs no key.

## Fetch in the data script

1. Open **Code** (Ctrl+Shift+K) and click **Data Script**.
2. Paste the script and click **Save**:

```python
try:
    repo = frappe.make_get_request("https://api.github.com/repos/frappe/builder", timeout=5)
    data.repo = {
        "name": repo["full_name"],
        "description": repo["description"],
        "stars": repo["stargazers_count"],
        "forks": repo["forks_count"],
        "url": repo["html_url"],
    }
except Exception:
    data.error = "GitHub did not answer. Try again in a minute."
```

3. Check the **Data Preview**: `repo` holds the five keys with live values.

![The Page Data Script dialog with the GitHub script and its Data Preview](images/external-api-1.webp)

*The preview makes the real request, so it is also the quickest way to see what a service returns before you pick keys.*

`frappe.make_get_request` is in scope in both sandboxes, the default one and the one a bench gets with `server_script_enabled`; it parses a JSON response into a dict, raises on any other status, and returns nothing for a host that resolves to a private address. Pass `headers={"Authorization": "Bearer ..."}` for a service that needs a key, and remember that anyone who can open the editor can read the script. `make_post_request` and its siblings exist only with `server_script_enabled`; see [Data script API](../dynamic-content/data-script-api.md).

## Bind and handle failure

1. Add a heading bound to `repo.name`, a paragraph bound to `repo.description`, and two text blocks bound to `repo.stars` and `repo.forks` through [**Data Key**](../dynamic-content/binding-data.md).
2. Add a link and bind its `href` to `repo.url` with **Type** `attribute`.
3. Add a paragraph bound to `error`, open **Options** and pick `error` under **Condition**, so it only renders when the request failed.
4. Click **Publish**.

Without the `try` block a failed request renders the error page for every visitor. With it, the page renders with the designed fallback text in the bound blocks and the error paragraph visible.

## About caching

Neither sandbox exposes `frappe.cache`, and a page with a data script is never served from the page cache, so the request runs on every visit. For a rate-limited or slow service, keep the call short with `timeout`, or move it out of the page: a scheduled job in your app can write the result to a doctype, or a whitelisted method can cache it, and the data script then reads that instead.

## Frequently asked questions

**Why is the preview empty on my bench?** The request itself failed, so `error` is set instead of `repo`. Check that the bench can reach the internet and that the address is not a private one.

**Can I fetch in the browser instead?** Yes. A [page script](../code/page-scripts.md) can call the service directly and write into the page; use it when the data is personal to the visitor or changes every few seconds. The data script is better for content search engines should see.

**Can I read another Frappe site?** With `server_script_enabled`, `FrappeClient` is in scope and logs in with an API key. Otherwise call its REST address with `make_get_request` and pass the token in `headers`.

**Does `except Exception` work in the sandbox?** Yes, and it catches a timeout, a bad status and a missing key alike. Narrower exception classes are only in scope with `server_script_enabled`.
