---
title: "Data script API"
slug: "data-script-api"
sidebar_position: 8
description: "The allowed modules, helpers and variables inside a data script, generated from the sandbox whitelist."
generated: true
---

This page lists what a data script can read and call: the names Builder puts in scope, what happens to the data it returns, and the globals each sandbox exposes.

## Where a data script runs

| Script | Runs | Names in scope | Result |
| --- | --- | --- | --- |
| Page data script | Every render of the page, and the Data Preview in the editor | `data`, `redirect` | `data` becomes the page data |
| Component data script | Every render of each instance, and the Component Data Preview in the editor | `component`, `props` | `component` becomes the component data, also passed to the block client script as `component_data` |

## Names in scope

| Name | Script | What it is |
| --- | --- | --- |
| `data` | Page data script | An empty `frappe._dict` to fill; every key becomes a data key |
| `redirect(location: str, http_status_code: int = 302)` | Page data script | Stops rendering and sends the visitor to `location`; ignored in the Data Preview |
| `component` | Component data script | An empty `frappe._dict` to fill with the component's data |
| `props` | Component data script | The instance's prop values, falling back to each prop's default |

## What happens to page data

| Topic | Behavior |
| --- | --- |
| Route variables | Read them from `frappe.form_dict` (also `args`); the editor's Data Preview passes the ones it knows through `get_page_data` |
| Query parameters | Also in `frappe.form_dict`; the `_` cache-buster key is removed first |
| Reserved key | `data.__content` is discarded |
| Page title | When `data.title` is truthy the browser title is set from `data.page_title` |
| Template context | Every data key is also available to the page's Jinja context, so blocks and head HTML can reference it |
| Browser copy | Functions and methods are stripped, then the rest is written to `window.page_data` |
| Caching | A page with a data script is never served from the page cache |

## Sandbox

| When | Globals | Executor |
| --- | --- | --- |
| `server_script_enabled` is set in common site config | Frappe's server script globals (`get_safe_globals`) | `safe_exec` |
| `server_script_enabled` is not set | Builder's smaller namespace (`get_safer_globals`) | `safer_exec` |

## Builder globals

Available in both sandboxes.

| Name | Backed by | Notes |
| --- | --- | --- |
| `json` | `safe_globals` | Same as the Frappe global of that name |
| `as_json` | `frappe.as_json` |  |
| `dict` | `safe_globals` | Same as the Frappe global of that name |
| `args` | `form_dict` | Route variables and query parameters of the request |
| `frappe.db.count` | `frappe.db.count` |  |
| `frappe.db.exists` | `frappe.db.exists` |  |
| `frappe.db.get_all` | `safe_get_all` | Permission checks are skipped and there is no page length limit unless you pass one; field names containing ( are dropped |
| `frappe.db.get_list` | `safe_get_list` | Field names containing ( are dropped |
| `frappe.db.get_single_value` | `frappe.db.get_single_value` |  |
| `frappe.form_dict` | `form_dict` | Route variables and query parameters of the request |
| `frappe.make_get_request` | `make_safe_get_request` | Refuses hosts that resolve to a private address |
| `frappe.get_doc` | `get_doc_as_dict` | Returns the document as a dict, not a Document object |
| `frappe.get_cached_doc` | `get_cached_doc_as_dict` | Returns the cached document as a dict |
| `frappe._` | `frappe._` |  |
| `frappe.session` | `safe_globals` | Same as the Frappe global of that name |
| RestrictedPython `safe_globals` |  | The restricted builtins RestrictedPython ships |
| Python builtins |  | See the builtins table |

## Frappe globals

Available only when `server_script_enabled` is on; the Builder globals above are then replaced by these.

| Name | Backed by | Notes |
| --- | --- | --- |
| `json.loads` | `json.loads` |  |
| `json.dumps` | `json.dumps` |  |
| `orjson` | `SAFE_ORJSON` |  |
| `as_json` | `frappe.as_json` |  |
| `dict` | `dict` |  |
| `log` | `frappe.log` |  |
| `_dict` | `frappe._dict` |  |
| `args` | `form_dict` | Route variables and query parameters of the request |
| `frappe.flags` | `empty dict` |  |
| `frappe.format` | `frappe.format_value` |  |
| `frappe.format_value` | `frappe.format_value` |  |
| `frappe.date_format` | `date_format` |  |
| `frappe.time_format` | `time_format` |  |
| `frappe.number_format` | `number_format` |  |
| `frappe.format_date` | `frappe.utils.data.global_date_format` |  |
| `frappe.form_dict` | `form_dict` | Route variables and query parameters of the request |
| `frappe.bold` | `frappe.bold` |  |
| `frappe.errprint` | `frappe.errprint` |  |
| `frappe.qb` | `frappe.qb` |  |
| `frappe.get_meta` | `frappe.get_meta` |  |
| `frappe.get_doc` | `frappe.get_doc` |  |
| `frappe.get_last_doc` | `frappe.get_last_doc` |  |
| `frappe.get_cached_doc` | `frappe.get_cached_doc` |  |
| `frappe.get_list` | `frappe.get_list` |  |
| `frappe.get_all` | `frappe.get_all` |  |
| `frappe.get_hooks` | `get_hooks` |  |
| `frappe.get_system_settings` | `frappe.get_system_settings` |  |
| `frappe.utils` | `datautils` | Date, number and string helpers from SAFE_DATA_UTILS |
| `frappe.get_url` | `frappe.utils.get_url` |  |
| `frappe.render_template` | `frappe.render_template` |  |
| `frappe.msgprint` | `frappe.msgprint` |  |
| `frappe.throw` | `frappe.throw` |  |
| `frappe.user` | `user` | The visitor's user id, Guest when not logged in |
| `frappe.get_fullname` | `frappe.utils.get_fullname` |  |
| `frappe.get_gravatar` | `frappe.utils.get_gravatar_url` |  |
| `frappe.get_identicon` | `frappe.utils.get_identicon` |  |
| `frappe.full_name` |  | The visitor's full name, Guest when not logged in |
| `frappe.session` | `dict with user, csrf_token` |  |
| `frappe.make_get_request` | `make_safe_get_request` | Refuses hosts that resolve to a private address |
| `frappe.socketio_port` | `frappe.conf.socketio_port` |  |
| `frappe.sanitize_html` | `frappe.utils.sanitize_html` |  |
| `frappe.log_error` | `frappe.log_error` |  |
| `frappe.log` | `frappe.log` |  |
| `frappe.db.get_list` | `frappe.get_list` |  |
| `frappe.db.get_all` | `frappe.get_all` |  |
| `frappe.db.get_value` | `frappe.db.get_value` |  |
| `frappe.db.get_single_value` | `frappe.db.get_single_value` |  |
| `frappe.db.get_default` | `frappe.db.get_default` |  |
| `frappe.db.exists` | `frappe.db.exists` |  |
| `frappe.db.count` | `frappe.db.count` |  |
| `frappe.db.escape` | `frappe.db.escape` |  |
| `frappe.db.sql` | `read_sql` | SELECT statements only |
| `frappe.website.abs_url` | `frappe.website.utils.abs_url` |  |
| `frappe.website.extract_title` | `frappe.website.utils.extract_title` |  |
| `frappe.website.get_boot_data` | `frappe.website.utils.get_boot_data` |  |
| `frappe.website.get_home_page` | `frappe.website.utils.get_home_page` |  |
| `frappe.website.get_html_content_based_on_type` | `frappe.website.utils.get_html_content_based_on_type` |  |
| `frappe.lang` |  | Language of the request, en by default |
| `frappe.json_handler` | `json_handler` |  |
| `style` | `dict with border_color` |  |
| `get_toc` | `get_toc` |  |
| `get_next_link` | `get_next_link` |  |
| `_` | `frappe._` |  |
| `scrub` | `scrub` |  |
| `guess_mimetype` | `mimetypes.guess_type` |  |
| `html2text` | `html2text` |  |
| `dev_server` | `frappe._dev_server` |  |
| `get_visible_columns` | `get_visible_columns` |  |
| `run_script` | `run_script` |  |
| `FrappeClient` | `FrappeClient` |  |
| `frappe.call` | `call_whitelisted_function` |  |
| `frappe.copy_doc` | `frappe.copy_doc` |  |
| `frappe.new_doc` | `frappe.new_doc` |  |
| `frappe.get_mapped_doc` | `get_mapped_doc` |  |
| `frappe.rename_doc` | `rename_doc` |  |
| `frappe.delete_doc` | `delete_doc` |  |
| `frappe.sendmail` | `frappe.sendmail` |  |
| `frappe.get_print` | `frappe.get_print` |  |
| `frappe.attach_print` | `frappe.attach_print` |  |
| `frappe.make_post_request` | `make_safe_post_request` |  |
| `frappe.make_put_request` | `make_safe_put_request` |  |
| `frappe.make_patch_request` | `make_safe_patch_request` |  |
| `frappe.make_delete_request` | `make_safe_delete_request` |  |
| `frappe.enqueue` | `safe_enqueue` |  |
| `frappe.is_job_queued` | `is_job_queued` |  |
| `frappe.db.set_value` | `frappe.db.set_value` |  |
| `frappe.db.add_index` | `frappe.db.add_index` |  |
| `frappe.db.commit` | `frappe.db.commit` |  |
| `frappe.db.rollback` | `frappe.db.rollback` |  |
| `frappe.db.after_commit` | `frappe.db.after_commit` |  |
| `frappe.db.before_commit` | `frappe.db.before_commit` |  |
| `frappe.db.after_rollback` | `frappe.db.after_rollback` |  |
| `frappe.db.before_rollback` | `frappe.db.before_rollback` |  |
| `frappe.<Exception>` | `frappe.exceptions` | Every exception class, so `raise frappe.Redirect` and friends work |
| RestrictedPython `safe_globals` |  | The restricted builtins RestrictedPython ships |
| `print` |  | Allowed; output is collected, not shown to visitors |

## Python builtins

| Builtins |
| --- |
| `abs`, `all`, `any`, `bool`, `dict`, `enumerate`, `isinstance`, `issubclass`, `list`, `max`, `min`, `range`, `set`, `sorted`, `sum`, `tuple` |

Source: `BuilderPage._get_page_data`, `BuilderPage.get_context` and `redirect` in builder/builder/doctype/builder_page/builder_page.py; `get_component_data` in builder/builder/doctype/builder_component/builder_component.py; `execute_script`, `safer_exec`, `get_safer_globals` and `clean_data` in builder/utils.py; `render_safe_globals`, `exec_safe_globals`, `get_python_builtins` and `is_safe_exec_enabled` in frappe/utils/safe_exec.py.
