---
title: "Client script API"
slug: "client-script-api"
sidebar_position: 7
description: "window.page_data, element and props access, helpers available to page and component scripts."
generated: true
---

This page lists what page client scripts and block client scripts can use, how and when Builder runs them on the published page and on the canvas, and what the developer settings restrict.

## Kinds of client script

| Kind | Where you write it | How it ships | When it runs |
| --- | --- | --- | --- |
| Page script | Code tab, attached to one page | Minified into a file under /files/page_scripts and loaded with a `script` tag at the end of the body | As the end of the body parses, before `window.page_data` is set; both exist by the time DOMContentLoaded fires |
| Page style | Code tab, attached to one page | Minified into a file under /files/page_styles and linked from the head | With the page's stylesheet |
| Global script | Settings, Global, Code | Same as a page script, loaded on every page before the page scripts | Same as a page script |
| Global style | Settings, Global, Code | Same as a page style, on every page | With the page's stylesheet |
| Block client script (JavaScript) | Properties panel, or the Code tab while editing a component | Wrapped once as `async function client_script_<hash>(component_data, props)` in a script tag at the top of the root, then called inline for each block | As the block's markup parses, before the page scripts and before `window.page_data` exists |
| Block client script (CSS) | Same editor, CSS tab | Wrapped in `@scope { }` inside a style tag placed inside the block, so selectors only match the block | With the block's markup |

## Load order on a published page

| Order | What | Source |
| --- | --- | --- |
| 1 | One script tag holding every block script function | `get_block_html` |
| 2 | Each block's inline call, `client_script_<hash>.call(element, component_data, props)`, placed after the block's children | `attach_client_script`, `create_client_script_tag` |
| 3 | Global script and page scripts as `script src` tags | `build_tag`, webpage_scripts.html |
| 4 | `window.page_data` | webpage_scripts.html |
| 5 | `window.frappe`, an empty object, plus `frappe.csrf_token` when the request has a session | webpage_scripts.html, `BaseTemplatePage` |
| 6 | Body HTML from site settings and page settings | webpage_scripts.html |

## Names in a block client script

| Name | On the published page | In the editor |
| --- | --- | --- |
| `this` | The block's element | The block's element on the canvas; in Restricted mode a proxy of it |
| `component_data` | The component data script's result for this instance, `{}` outside a component | The same, resolved by the editor |
| `props` | The instance's prop values, `{}` outside a component | The same |
| `document` | The page document | The page document in Unrestricted mode; in Restricted mode a proxy of the canvas root, so queries cannot reach the editor |
| `events` | `window.events`, see Events | A copy bound to the canvas root in Restricted mode |
| `window.page_data` | The page data, once the body has parsed | Not set |
| Return value | Ignored | A returned function runs as cleanup before the script runs again |

## Events

| Function | Behavior |
| --- | --- |
| `events.dispatch(name, data, target = document)` | Fires a `CustomEvent` named `name` on `target` with `data` as `event.detail` |
| `events.listen(name, callback, target = document)` | Calls `callback(data, event)` for each event; returns a function that removes the listener |

## Block scripts in the editor

The **Execute Block Client Scripts in Editor** setting under Settings, Global, Developer (`execute_block_scripts_in_editor`, options Don't Execute, Restricted, Unrestricted, default Restricted) decides how the canvas runs block JavaScript.

| Setting value | Effect |
| --- | --- |
| Don't Execute | Block JavaScript never runs on the canvas; the block's HTML attributes are not applied either |
| Restricted (default) | Runs inside a proxy sandbox scoped to the canvas, see the rules below |
| Unrestricted | Runs against the real editor document with the block's element as `this` |

## When the canvas runs a block script

| Timing | Behavior |
| --- | --- |
| Runs | When the block mounts, and again whenever its element, script, component data, resolved props or the setting change; the previous run's cleanup function runs first |
| Skipped | While the page is still loading, and for a component instance until its component data has arrived |
| CSS | Block CSS is applied per breakpoint on the canvas in every mode |

## Restricted mode rules

| Rule | Detail |
| --- | --- |
| Reads that return `undefined` | `ownerDocument`, `document`, `defaultView`, `window`, `globalThis`, `parentElement`, `parentNode`, `innerHTML`, `outerHTML` |
| Writes that throw | `innerHTML`, `outerHTML` |
| Globals that are `undefined` | `window`, `globalThis`, `eval`, `Function`, `setTimeout`, `setInterval` |
| Node insertion | Inserting a node that lives outside the canvas throws |
| Click handlers | With **Prevent Click Emulation** on (the `restrict_click_handlers` setting, default on), adding or removing a `click` or `dblclick` listener throws |
| Cleanup | Every listener added through the proxy is removed when the script re-runs or the block unmounts |

Source: `get_block_html`, `build_tag`, `attach_client_script` and `create_client_script_tag` in builder/builder/doctype/builder_page/builder_page.py; builder/templates/generators/webpage.html and webpage_scripts.html; `BuilderClientScript.update_script_file` in builder/builder/doctype/builder_client_script/builder_client_script.py; `executeClientScriptRestricted` and `executeClientScriptUnrestricted` in frontend/src/utils/scriptSandbox.ts; `emulateBlockClientScript` in frontend/src/components/BuilderCanvas.vue; the block script watcher in frontend/src/components/BuilderBlock.vue; frontend/src/components/Settings/GlobalDeveloper.vue.
