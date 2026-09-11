---
title: "Troubleshooting"
slug: "troubleshooting"
sidebar_position: 1
description: "Data script errors, build failures on install, access to the editor, pages that will not publish, broken drafts, uploads and Bob."
---

Learn how to read the error Builder or the framework shows you, find its cause, and fix it. Each section opens with the exact text you see.

## A published page shows "There was an error building this page"

Visitors get the framework's error page, titled `Server Error`, with the message `There was an error building this page`. In the editor the same page raises the toast `There was an error while fetching page data`, whose description is the last line of the traceback, typically:

```
AttributeError: 'NoneType' object has no attribute 'title'
```

The [data script](../dynamic-content/data-script.md) raised. A key you never set on `data` reads as `None`, so the next lookup on it fails, and visitors never see the traceback.

1. Open the page in the editor and read the toast's description; it names the failing line.
2. Open the **Code** tab and guard the lookup, for example `if not data.post: redirect("/blog")`; `redirect(location)` is available inside the script.
3. Reload the editor until the toast stops, then click [**Publish Changes**](../pages-and-publishing/preview-and-publish.md).

## A data script fails with `module has no attribute 'get_list'`

```
AttributeError: module has no attribute 'get_list'
```

Unless the framework setting `server_script_enabled` is on, Builder runs the script in its own smaller namespace, where `frappe` exposes only `frappe.db.count`, `exists`, `get_all`, `get_list` and `get_single_value`, plus `frappe.get_doc`, `frappe.get_cached_doc`, `frappe.make_get_request`, `frappe.form_dict`, `frappe.session` and `frappe._`. Both namespaces are listed in [Data script API](../dynamic-content/data-script-api.md).

1. Replace `frappe.get_list` with `frappe.db.get_list` and `frappe.get_all` with `frappe.db.get_all`.
2. If you need the full framework namespace, run `bench set-config -g server_script_enabled 1` and restart the bench.

## bench build fails for builder

```
yarn build failed for builder
Run again with --verbose for more details.
```

You may see `yarn install failed for builder` instead, or `Please update your node version to 18` first. `bench build` compiles the editor, a Vite app under `frontend/`, by running Builder's `yarn build`, which needs Node 18 or later and the `frappe-ui` git submodule. The built files are not committed, so `/builder` has nothing to load until the build succeeds. Setup steps are in [Install and set up](../getting-started/install.md).

1. Run `node -v` and install Node 18 or later; Builder's CI builds on Node 24.
2. From `apps/builder`, run `yarn dev-setup` to fetch the submodule and install dependencies.
3. Run `bench build --app builder --verbose` and fix the first error it prints.

## Builder is missing after login, or /builder says you lack permission

The apps screen after login has no Builder tile, and `/builder` shows the alert `You do not have permission to access this page` before sending you to `/app`, or to the login page if you were signed out.

Both checks ask whether the user is **Administrator** or can write `Builder Page`, which only the System Manager and **Website Manager** roles can. See [Users and invitations](../site/users.md).

1. As **Administrator**, open **Settings** > **Users** in Builder and invite the user; accepting grants the Website Manager role.
2. Alternatively, open the user at `/app/user` and add the Website Manager role yourself.
3. Ask the user to reload `/builder`; the answer is cached until the page reloads.

## A page will not publish

**Publish** is disabled, or clicking it returns one of:

```
Template pages can only be modified in developer mode.
Site is in read-only mode
Please select an app for this standard page
App {0} is not installed
You do not have permission to modify pages
```

In order: the page belongs to a shipped template group, the site is being updated, a [standard page](../code/standard-pages.md) has no app or an app that is not installed, or your user cannot write `Builder Page`.

1. For a template page, create a new page from the template; template pages are locked unless the bench runs in developer mode.
2. For the read-only notice, wait; the editor polls every ten seconds and toasts `Site is back online` when you can continue.
3. For a standard page, open **Settings** and pick an installed app under **App**, or turn the standard flag off.
4. For the last message, follow the section above.

## The canvas is blank after restoring a version

The editor opens but never draws the page, and the browser console shows a `SyntaxError` from `JSON.parse`. A restore that succeeds but loses a component toasts instead:

```
Component {0} was deleted and will not render
```

The editor parses the draft blocks, falling back to the live blocks, before drawing, and a restore writes the version's blocks into the draft. Damaged JSON throws and nothing is drawn. See [Version history](../pages-and-publishing/version-history.md).

1. Open **Version History** from the arrow next to **Publish** and restore an earlier version; each restore rewrites the draft.
2. If every version fails, clear the draft from `bench --site <site> console` with `frappe.db.set_value("Builder Page", "<page name>", "draft_blocks", None)` and `frappe.db.commit()`; the editor then loads the live blocks.
3. For the component warning, delete the instance or recreate the [component](../components/create-component.md) from the **Components** tab.

## Images are not converted to WebP, or an upload fails

The upload fails with `File size exceeded the maximum allowed size of {0} MB`, a `.png` or `.jpg` keeps its format after upload, or the toast reads `Failed to convert image to WebP`.

Builder converts only `.png`, `.jpeg` and `.jpg` files stored under `/files`, and only while **Auto convert images to WebP** is on; converted images are also shrunk to 2048 px on the longest edge. The framework caps uploads at `max_file_size` in site config, 10 MB by default. Storage is explained in [Assets](../styling/assets.md).

1. Open **Settings**, choose **General** under the site settings and turn on **Auto convert images to WebP**.
2. For an image already on the page, select it, open **Image Options** and click **Convert to WebP** (a remote image shows **Serve Locally** instead).
3. For larger files, raise the cap in bytes: `bench --site <site> set-config max_file_size 52428800`.

## Bob does not respond

The **Bob AI** tab has no model to pick, or the setup flow reports:

```
This site is missing Builder's AI tables. Run bench migrate on it, then reopen.
```

Checking a key can also answer `Please set an OpenRouter API key`, `Add a model to this provider first` or `That key was rejected. Check you copied all of it, and that it hasn't been revoked.` Bob counts as configured only when a key exists, on a provider or as the OpenRouter key in site settings, and at least one model is enabled. Setup is in [Set up an AI provider](../bob/ai-provider.md).

1. If the tables message appears, run `bench --site <site> migrate` and reopen the editor.
2. Open **Settings**, go to **AI**, connect a provider with its key and enable at least one model.
3. Read the check result: `The key is valid, but the account has no credit or is rate limited right now.` means the key works and the account needs attention elsewhere.
4. Close the dialog; the **Bob AI** tab refetches its models when **Settings** closes.

## Frequently asked questions

**Where are the server logs?** Failed editor requests with a 500 status are recorded in the framework's Error Log at `/app/error-log`. A live page that fails to build is shown on the error page but not recorded there, so reproduce it in the editor to get the traceback. Process output lands in the bench's `logs/` folder.

**Why does the live page hide the traceback?** The framework prints it only for a system user when the "Allow Error Traceback" system setting is on, or on a development server. Visitors always get the plain error page.

**How do I report a bug?** Open an issue at [github.com/frappe/builder/issues](https://github.com/frappe/builder/issues) with the steps to reproduce, what you expected, a screenshot, and the output of `bench version` so the maintainers know which Builder and Frappe versions you run.

**Where can I ask for help?** In the [Telegram group](https://t.me/frappebuilder) or the [Frappe Builder forum](https://discuss.frappe.io/c/frappe-builder/83).
