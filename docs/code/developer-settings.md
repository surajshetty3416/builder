---
title: "Developer settings"
slug: "developer-settings"
sidebar_position: 9
description: "External editor access, click emulation, and other switches on the Developer tab."
---

This page lists every option under **Developer** in the **Global** group of the Settings dialog, its field on the `Builder Settings` record, and what developer mode on the site unlocks elsewhere in Builder.

![The Developer pane of the site settings](images/developer-settings-1.webp)

*Both options only affect the canvas; the published page runs every block client script in full.*

## Options

| Label | Field | Values | Default | Effect |
| --- | --- | --- | --- | --- |
| **Execute Block Client Scripts in Editor** | `execute_block_scripts_in_editor` | `Don't Execute`, `Restricted`, `Unrestricted` | `Restricted` | How the canvas runs the JavaScript of a [block client script](../components/scripts-and-css.md). `Don't Execute` also stops the block's HTML attributes from being applied on the canvas. |
| **Prevent Click Emulation** | `restrict_click_handlers` | On, off | On | In `Restricted` mode, adding or removing a `click` or `dblclick` listener from a block script throws, so a script cannot swallow the clicks you use to select blocks. |

The pane closes with a note: block scripts are executed in a sandboxed environment, which may have limitations and might not perfectly replicate live site behavior, and executing untrusted scripts could be unsafe.

## Execution modes

| Value | What the script sees on the canvas |
| --- | --- |
| `Don't Execute` | Nothing runs. Block CSS is still applied. |
| `Restricted` | `this` is a proxy of the block's element scoped to the canvas. `document` is a proxy of the canvas root; `window`, `globalThis`, `eval`, `Function`, `setTimeout` and `setInterval` are undefined; reading or writing `innerHTML` and `outerHTML` is blocked; inserting a node from outside the canvas throws. Listeners added through the proxy are removed before the script runs again. |
| `Unrestricted` | The real editor document, with the block's element as `this`. |

In every mode the script runs when the block mounts and again whenever its element, code, component data, resolved props or this setting changes, with the previous run's cleanup function called first. The full rules are in [Client script API](client-script-api.md).

## The same fields in the desk

| Editor label | Desk label on `Builder Settings` |
| --- | --- |
| Execute Block Client Scripts in Editor | Execute Block Scripts in Editor |
| Prevent Click Emulation | Restrict Click Handlers |

## What developer mode unlocks

Developer mode is a site setting, `developer_mode` in the site config, not an option in this pane. When it is on, Builder shows or allows:

| Feature | Where |
| --- | --- |
| The **Standard Page** switch and the **App** select | **Settings**, **Current Page**, **General**; see [Standard pages in your app](standard-pages.md) |
| Export of standard pages, their scripts and components into the app on every save | Server side, on save |
| [**Save as Block Template**](../canvas-and-blocks/block-templates.md) on a block, and editing a block template by double-clicking it in **Insert** | Block context menu and the Insert tab |
| The [**Domains**](../site/domains.md) entry in site settings, also shown on Frappe Cloud sites | **Settings**, **Global** |
| Editing and deleting the source pages of a shipped [template group](../getting-started/templates.md) | The editor |
