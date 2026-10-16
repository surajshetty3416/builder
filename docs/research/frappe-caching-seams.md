# What caching seams does Frappe give a custom page renderer?

Research for the Builder performance map, ticket `02-frappe-caching-seams`. Researched 2026-10-16.

## Sources and versions

- **Frappe**: `/home/t3run/frappe-bench/apps/frappe`, branch `develop`, commit `11fb935` (2026-09-19), `__version__ = "17.0.0-dev"` (`frappe/__init__.py:144`). Unless stated otherwise, a `path:line` citation is relative to this checkout.
- **Werkzeug** 3.1.6 in the bench venv: `/home/t3run/frappe-bench/env/lib/python3.14/site-packages/werkzeug/` (cited as `werkzeug/...`).
- **bench CLI** 5.31.0 (pipx): `/home/t3run/.local/share/pipx/venvs/frappe-bench/lib/python3.12/site-packages/bench/` (cited as `bench/...`). Production nginx config template: `bench/config/templates/nginx.conf`.
- **nginx** behaviour comes from the official docs: [ngx_http_headers_module](https://nginx.org/en/docs/http/ngx_http_headers_module.html), [ngx_http_core_module `etag`](https://nginx.org/en/docs/http/ngx_http_core_module.html#etag) and [CHANGES-1.8](https://nginx.org/en/CHANGES-1.8).
- **Builder** (read only, the main tree at `5445e646`): BP = `builder/builder/doctype/builder_page/builder_page.py`, SCR = `builder/templates/generators/webpage_scripts.html`.
- **Live checks** used `curl` against the local bench (`localhost:8005`, site `builder.test`). That bench runs with `developer_mode: 1` and `bench start`, which sets `DEV_SERVER`. Its Cache-Control headers therefore differ from production; see §2.

## Answers in brief

| Question | Answer |
|---|---|
| `cache_html` | Redis key `website_page::<renderer.path>`, a dict `{lang: html}` with a fixed 30-minute TTL. Any query string disables both reading and writing the cache. A renderer can replace `render()` and/or `get_html()` freely and can then use its own key, its own TTL and its own query-param policy. The undecorated render is reachable as `DocumentPage.get_html.__wrapped__`. |
| `Cache-Control` | Default is `no-store,…` (`app.py:267`). `cache_html` sets `private,max-age=300,stale-while-revalidate=10800` through `frappe.local.response_headers`, which is applied last. A renderer can send `public, s-maxage=…`. When it does, Frappe **deliberately stops writing cookies** (`app.py:286-289`). This is safe for Guests: they get CSRF token `"None"` and no CSRF check. It breaks for logged-in users served the shared copy (their POSTs fail CSRF, and sid cookie refresh and expiry clearing are skipped) and for `authenticated_access` pages. |
| Invalidation | `clear_cache(route)` deletes exactly one page key, plus the routing caches and the whole `website_404` hash. A full `clear_cache()` deletes every `website_page::*` key with a Redis `KEYS` scan. Every website-generator save fires a per-route clear up to twice (now, then after commit or rollback). Full clears fire on Website Settings, Theme or Script saves, on saves of DocTypes that have web views, on `migrate` and on `clear-cache`. Nothing purges a CDN. |
| Save hooks | `run_post_save_methods` calls `on_update` → `clear_cache()` → … → `on_change`. `WebsiteGenerator.on_change` enqueues `update_index_for_path`, which does a **full Guest render** in a worker. No flag skips these hooks. Skip them by overriding `clear_cache()`, `allow_website_search_indexing()` or `on_change()` in the generator. |
| Production serving | `/assets`: nginx, `Cache-Control: max-age=31536000`, ETag/Last-Modified, and it **drops** the server-level security headers. `/files`: nginx from `sites/<site>/public`, **no** Cache-Control, ETag/Last-Modified. App `www` files (`/builder_assets/...`): proxied to gunicorn and `StaticPage`, which sends `no-store`, 5 guest cookies and no ETag. nginx does not cache proxied pages. |
| Conditional requests | Frappe sends no ETag or Last-Modified and never returns 304 for rendered pages. Werkzeug's `Response.add_etag()` / `make_conditional()` are available to a renderer and do weak If-None-Match comparison with an empty 304 body. |

## 1. `cache_html`: keying, storage, invalidation, and overriding it

### How a renderer is chosen and called

- `PathResolver.resolve` (`frappe/website/path_resolver.py:37-85`) checks the `website_404` hash, then redirects, then the `website_path_resolver` hook. It then tries `[*custom page_renderer hooks, StaticPage, WebFormPage, DocumentPage, TemplatePage, PrintPage, ListPage]` (`:69-78`). For each one it builds `renderer(endpoint, http_status_code)` and returns the first whose `can_render()` is truthy (`:80-83`). A hooked renderer only needs `can_render` and `render` attributes (`:92-111`).
- `get_response` calls `renderer_instance.render()` and returns the result, a werkzeug `Response` (`frappe/website/serve.py:12-23`). Exceptions go to `handle_exception`, which maps Redirect, PermissionError and PageDoesNotExistError to renderers (`serve.py:26-37`).
- `can_render()` runs on **every** request, before any cache lookup. So a cache inside `render()` cannot skip `BuilderPageRenderer.can_render` (BP:71-88, `find_page_with_path` plus the dynamic-route loop and `validate_access`). The per-request floor from `init_request` (DB connect, session, form_dict; `frappe/app.py:190-221`) also remains.

### The decorator

`DocumentPage.render` is `get_html()` → `add_csrf_token(html)` → `build_response(html)` (`frappe/website/page_renderers/document_page.py:40-44`). `get_html` is decorated with `@cache_html` (`:46-52`). `BuilderPageRenderer(DocumentPage)` inherits both (BP:70) and overrides neither.

`cache_html` (`frappe/website/utils.py:542-571`):

- **Key**: `f"website_page::{args[0].path}"`, the renderer's `self.path` (`:548`). `BaseRenderer.__init__` strips `/` and spaces from it (`page_renderers/base_renderer.py:6-11`). Redis prefixes the key with the site's `db_name` (`frappe/utils/redis_wrapper.py:53-63`). The query string is **not** part of the key.
- **Value**: a dict `{frappe.local.lang: html}`. A read only hits when the current `lang` is present (`:554-556`). A write does read-modify-write on the dict (`:564-566`), which is not atomic.
- **TTL**: hard-coded `expires_in_sec=30 * 60` (`:566`). Nothing exposes a setting for it.
- **Read gate**: `can_cache(no_cache)`, where `no_cache` is the *request's* `Cache-Control: no-cache` (`:551-552`). Browsers send it on a hard reload, so that skips the read but still allows the write.
- **Write gate**: `can_cache(context.no_cache)`, evaluated after rendering (`:562-563`). So `context.no_cache` and a `frappe.local.no_cache` set *during* rendering only block the write.
- **Headers**: on a hit and on a write it calls `frappe.local.response_headers.update({"Cache-Control": "private,max-age=300,stale-while-revalidate=10800"})` (`:550, 559, 567`). On a hit it also sets `frappe.local.response.from_cache = True`, which shows up as `X-From-Cache` (`:558`, `:580`).

`can_cache(no_cache=False)` (`frappe/website/utils.py:50-59`) works through these checks in order:

1. `frappe.flags.force_website_cache` set → True. Only tests use this flag (`frappe/tests/test_website.py:351`); it overrides every other check.
2. `conf.disable_website_cache` or `conf.developer_mode` set → False.
3. `frappe.local.no_cache` set → False.
4. **any** `frappe.request.query_string` → False.
5. Otherwise it returns `not no_cache`.

Who sets `frappe.local.no_cache`: dynamic routes in the router (`frappe/website/router.py:81`), `ListPage` (`list_renderer.py:29`), the search indexer (`frappe/search/website_search.py:60`), plus Builder's own code (BC:252 per the background doc).

Language resolution matters for any shared cache. For Guests, `frappe.local.lang` comes from `?_lang=`, then the `preferred_language` cookie, then `Accept-Language` (`frappe/translate.py:36-80`).

### Overriding it: what's possible without touching Frappe

**Yes. A renderer can own the cache completely.** Three properties of the code make this possible:

- The decorator wraps only `DocumentPage.get_html`. A subclass that defines its own `get_html` or `render` replaces it through normal method resolution.
- `cache_html` uses `functools.wraps` (`utils.py:546`), so the undecorated body is available as `DocumentPage.get_html.__wrapped__`.
- `can_cache()` and `delete_page_cache()` are plain module functions that a renderer can call or re-implement.

Seam shape: override `render()`, keep Frappe's post-cache steps, and swap the cache step:

```python
class BuilderPageRenderer(DocumentPage):
    def render(self):
        html = self.cached_html()              # own key / TTL / query policy
        html = self.add_csrf_token(html)       # must stay per-request, after the cache
        response = self.build_response(html)   # X-Page-Name, X-From-Cache, Link preload
        # Cache-Control: set on frappe.local.response_headers (see §2), or on response
        return response

    def cached_html(self):
        render = lambda: DocumentPage.get_html.__wrapped__(self)  # undecorated render
        ...  # read Redis → on miss render() → check self.context.no_cache /
             # frappe.local.no_cache AFTER render → frappe.cache.set_value(key, ..., expires_in_sec=TTL)
```

What a replacement must preserve:

1. **Skip conditions.** The `developer_mode` / `disable_website_cache` check, `frappe.local.no_cache` and `context.no_cache` (checked *after* rendering, because Builder sets them during `get_context`), and lang-keying.
2. **CSRF after the cache.** `add_csrf_token` must run after the cache step, because the cached HTML holds the `<!-- csrf_token -->` placeholder (`page_renderers/base_template_page.py:18-25`).
3. **The marketing-param policy.** `can_cache()` refuses *any* query string (`utils.py:57-58`). To ignore `utm_*`, `gclid` or `fbclid`, the renderer must use its own predicate: strip those params, and treat the request as cacheable only if nothing else is left. Those params still end up in `frappe.form_dict`, so this is only correct while nothing that renders from `form_dict` is cached. Builder already sets `no_cache` for `page_data_script` and dynamic routes (background doc §2).
4. **Invalidation.** There are two options:
   - **Reuse the exact key** `website_page::<path>` with the same `{lang: html}` shape, only under looser conditions. All Frappe invalidation keeps working: `delete_page_cache(path)` deletes exactly that key (`utils.py:35-39`).
   - **Use a different key or prefix**, then invalidate it from the `website_clear_cache` hook. `clear_cache()` calls every hooked method with `path`, or `None` on a full clear (`utils.py:424-425`). Builder's `hooks.py` doesn't define this hook today. A full `frappe.clear_cache()` deletes every site key anyway, except keys listed in the `persistent_cache_keys` hook (`frappe/cache_manager.py:306-311`).
5. **TTL.** It's just `frappe.cache.set_value(key, val, expires_in_sec=…)` (`redis_wrapper.py:65-81`). `@redis_cache(ttl=…)` (`frappe/utils/caching.py:173-212`) and `frappe.client_cache` also exist. `client_cache` is an in-process cache with Redis invalidation, 10-minute local TTL and 1024 keys, and is documented as "internal… not huge values" (`redis_wrapper.py:472-500`), so it's unsuitable for page HTML but fine for small hot lookups.

## 2. `Cache-Control` on rendered pages

### What sets it, in order

1. **The renderer's own Response headers.** `build_response(..., headers=)` copies `self.headers` into the response (`utils.py:574-589`; `page_renderers/base_renderer.py:24-27`). `DocumentPage` doesn't set any.
2. **`process_response`** (`frappe/app.py:262-292`), which runs for every request after the after-request hooks (`app.py:170-177`):
   - `response.headers.setdefault("Cache-Control", "no-store,no-cache,must-revalidate,max-age=0")` (`:259, 267`), the "default for all requests".
   - `response.headers.update(frappe.local.response_headers)` (`:284`). Werkzeug `Headers.update` **replaces** existing keys (`werkzeug/datastructures/headers.py:503-524`). So whatever `cache_html` (or `http_cache`, or `reportview`) put in `frappe.local.response_headers` wins over the renderer's Response headers.
   - **The cookie gate**: `public_cache = any("public" in h for h in response.headers.getlist("Cache-Control"))`. If it is true, `cookie_manager.flush_cookies` is **not** called (`:286-289`). The comment reads "only if response is non-cacheable to avoid proxy cache invalidation".
   - When `frappe._dev_server` is set (env `DEV_SERVER`, `frappe/__init__.py:225`), every response's Cache-Control is overwritten to `no-store` (`app.py:291-292`). `bench start` sets `DEV_SERVER=true` (`bench/utils/system.py:155-156`). The production supervisor runs plain gunicorn (`bench/config/templates/supervisor.conf:7`), so this never applies in production. It does mean **Cache-Control experiments on the local `bench start` bench are meaningless**.

Consequence for a renderer: to send `public`, set it on `frappe.local.response_headers["Cache-Control"]`, which is applied last and is also what the cookie gate inspects. Alternatively, skip `cache_html` so nothing overrides the Response header. The existing helper `@http_cache(public=True, max_age=…)` (`caching.py:215-258`) only works for whitelisted API methods: it checks the method's qualified name against `request.path` (`:252`). It has no `s-maxage` option, but it shows the expected shape: `frappe.local.response_headers.set("Cache-Control", …)`.

No Frappe code sends `public` for web pages. The only `private` page header is `cache_html`'s, plus `frappe/desk/reportview.py:110`.

### What a Guest response looks like today (observed)

`curl -D - http://localhost:8005/pleat/studio`, a published Builder page, returns:

- `Cache-Control: no-store,no-cache,must-revalidate,max-age=0` (developer mode, so there's no page cache, and `DEV_SERVER` is set)
- `X-Page-Name`, `X-From-Cache: False`
- **five `Set-Cookie` headers**: `sid=Guest` (HttpOnly, Max-Age 7 days), `system_user=no`, `full_name=Guest`, `user_id=Guest`, `user_lang=en`
- in the body: `frappe.csrf_token = "None"`

The cookies come from `LoginManager.set_user_info` → `CookieManager.init_cookies` / `set_cookie` (`frappe/auth.py:196-224`, `:402-407`). `sid` carries `max_age`, so the `deduplicate=True` short-circuit (`auth.py:423-429`) never applies to it, and it is re-sent on every response.

### CSRF: why sharing among Guests is safe, and where it breaks

- **The Guest token is literally `"None"`.**
  - All Guests share the `Guest` session (`frappe/sessions.py:257-266`, `:412-415`), and its data is just `{"user": "Guest"}` (`sessions.py:359-361`). It has no `csrf_token`.
  - `add_csrf_token` still injects `frappe.csrf_token = "{csrf_token}"`, which renders as `"None"` (`page_renderers/base_template_page.py:18-23`).
  - So **every Guest gets byte-identical HTML**.
- **Guests are not CSRF-checked.** `validate_csrf_token` returns early when the session has no saved token (`auth.py:83-96`, the `not (saved_token := …)` clause).
- **Logged-in users get a real token, generated lazily.** `get_csrf_token()` creates it on first call (`sessions.py:201-211`); `/desk` calls it, for example (`frappe/www/desk.py:65`).
- **Where it breaks.** Suppose a shared cache keyed only on the URL serves the Guest copy to a logged-in user whose session has a token. Their unsafe requests send `X-Frappe-CSRF-Token: None` and fail with `CSRFTokenError` (`auth.py:83-99`). The only exception is a Referer or Origin listed in `allowed_referrers` (`auth.py:104-120`).
  - Builder's view-tracking and click-tracking POSTs send `frappe.csrf_token` (SCR:11-13). They would fail for those users, and so would any page client script that POSTs.

### What breaks if a renderer sends `public, s-maxage=…`

1. **Cookies are silently dropped** for that response (`app.py:286-289`).
   - For Guests that's harmless: a missing `sid` cookie resolves to `Guest` anyway (`sessions.py:227-230`). Builder's "Edit in Builder" badge reads `document.cookie` for `user_id=` and simply won't show without it (SCR:18).
   - Cookies that a render path *meant* to set are also lost, for example expired-session cleanup via `clear_cookies()` (`sessions.py:351-353`, `auth.py:469-474`).
2. **Logged-in users must never receive `public`.**
   - Their `sid` Max-Age refresh and the expired-session cookie deletion stop happening.
   - Their per-session CSRF token would be stored in a shared cache.
   - **Required condition**: `frappe.session.user == "Guest"`.
3. **`authenticated_access` pages must never be public.** `validate_access` raises PermissionError for Guests (BP:90-94), but a CDN would serve the logged-in copy to anyone.
4. **No-cache pages must not be public.** Don't send `public` when `context.no_cache` or `frappe.local.no_cache` is set: dynamic routes, data scripts, previews. The same applies to non-200 responses: `handle_exception` responses come from other renderers, so this mostly takes care of itself.
5. **The CDN must bypass the cache for logged-in requests.** Frappe has no `Vary: Cookie`. The CDN must skip its cache when a non-`Guest` `sid` cookie is present, otherwise logged-in users get the CSRF failure above. This is CDN configuration, outside Frappe.
6. **Language varies per Guest.** It comes from the `Accept-Language` header and the `preferred_language` cookie (`translate.py:36-80`). A multilingual site needs `Vary: Accept-Language` or one language per URL.
7. **Staleness is bounded only by `s-maxage`.**
   - Frappe and nginx never purge a CDN (§3). Toggling Website Settings `enable_view_tracking`, which is baked into the HTML (SCR:11), takes up to `s-maxage` to reach visitors.
   - An app could purge from the `website_clear_cache` hook.
8. **View tracking still works.** It's client-side: a POST to `make_view_log` per page view (SCR:13). Guests aren't CSRF-checked, so CDN hits are still counted.

## 3. Invalidation: what clears what, and how often

### `frappe.website.utils.clear_cache(path=None)` (`utils.py:392-425`)

Always:

- `clear_routing_cache()` (`frappe/website/router.py:319-329`): the redis-cached `_find_matching_document_webview`, `get_dynamic_web_pages`, `get_published_web_forms` and `get_public_pages_from_doctypes`, plus `home_page`.
- Deletes `website_generator_routes`, `website_pages`, `website_full_index`, `languages_with_name`, `languages` and **all of `website_404`** (`:399-406`, `:422`).
- Calls the `website_clear_cache` hooks with `path` (`:424-425`).

With a `path`:

- `hdel website_redirects[path]` and `delete_page_cache(path)`, which deletes the single key `website_page::<path>` (`:408-410`, `:35-37`).

With no `path`:

- `frappe.clear_cache("Guest")`, i.e. the Guest user cache (`cache_manager.py:304-305`, `:92-102`).
- `delete_page_cache()` → `delete_keys("website_page::")`. That's a Redis `KEYS <db>|website_page::*` scan followed by a delete (`redis_wrapper.py:152-164`).
- Also deletes `portal_menu_items`, `home_page`, `website_route_rules`, `doctypes_with_web_view` and `website_redirects` (`:411-420`).

`frappe.clear_cache()` with no arguments deletes **every** key of the site except `persistent_cache_keys` hook entries, then calls the `clear_cache` hooks and `clear_routing_cache` (`cache_manager.py:292-334`).

### When it fires

| Trigger | Scope | Source |
|---|---|---|
| Any save of a `WebsiteGenerator` doc | `clear_cache(self.route)` **now**, then again on `after_commit` **or** `after_rollback` | `document.py:1914-1915` → `website_generator.py:68-73` |
| Delete of a WebsiteGenerator doc | same, via `doc.clear_cache()` | `frappe/model/delete_doc.py:231` |
| Insert during data import | skipped (`frappe.flags.in_import and self.is_new()`) | `document.py:1914` |
| `doc.db_set` / `frappe.db.set_value` | **no** website clear. `set_value` clears the document cache only. `db_set` still runs `on_change`. | `document.py:1965-2024`, `database.py:1011-1014` |
| Comment added on a doc with a route | path | `core/doctype/comment/comment.py:334-336`, `templates/includes/comments/comments.py:86` |
| Web Template save | path per using page | `website/doctype/web_template/web_template.py:63` |
| Website Settings save | **full** website clear + Guest + **full `frappe.clear_cache()`** | `website_settings.py:142-155` |
| Website Theme save (current theme) | same as Website Settings | `website_theme.py:87-92` |
| Website Script save | full website clear + Guest | `website_script.py:24-30` |
| DocType save with `has_web_view` | full website clear | `core/doctype/doctype/doctype.py:422-428` |
| `bench migrate` | full website clear | `frappe/migrate.py:106` |
| app install | full website clear | `frappe/installer.py:690-693` |
| `bench clear-cache` / `clear-website-cache` | full | `frappe/commands/utils.py:140-167` |
| Any `clear_user_cache(None)` / global clear | full website clear | `cache_manager.py:103-118` |
| Expiry | 30 min per route key | `utils.py:566` |

Builder adds its own clears on top: `clear_route_cache` (BP:298-301) on route, publish or blocks changes, plus the clears listed in background doc §2. Every per-route clear also wipes the whole `website_404` hash and the routing caches. So on a site with many 404 probes, each Builder Page save, autosaves included, re-opens all 404 lookups.

## 4. Save hooks that touch website caches, and how to skip them

### What runs on save

The order is `run_post_save_methods` (`frappe/model/document.py:1895-1927`):

1. `on_update`
2. `clear_cache()`, unless importing a new doc
3. `notify_update()`, a realtime `doc_update`
4. `update_global_search`
5. `save_version`
6. `on_change`

`run_method` also fires `doc_events` hooks, notifications, webhooks, server scripts and automations (`:1689-1711`).

`WebsiteGenerator` (`frappe/website/website_generator.py`) adds:

- **`clear_cache()`** (`:68-73`): `Document.clear_cache` (`frappe.clear_document_cache`, `document.py:1929-1930`), then website `clear_cache(self.route)`, then the same again `after_commit` and `after_rollback`.
- **`on_update()`** (`:82-84`):
  - `send_indexing_request()` enqueues a Google Indexing API publish, only if Website Settings `enable_google_indexing` is on (`:137-150`).
  - `remove_old_route_from_index()` (`:157-167`). Note the condition: it *returns early when indexing is allowed*, and otherwise removes the old route synchronously.
- **`on_change()`** → `update_website_search_index()` (`:86-89`, `:169-184`): if `meta.index_web_pages_for_search` is set and the doc is published, it does `frappe.enqueue(update_index_for_path, path=self.route, enqueue_after_commit=True)`. Otherwise it enqueues `remove_document_from_index`. Both are skipped in tests.
- **`on_trash()`** (`:91-98`): clear_cache, a Google `URL_DELETED` request, and removal from the index.

`update_index_for_path` → `WebsiteSearch.update_index_by_name` → `get_document_to_index` (`frappe/search/website_search.py:51-74, 131-133`; `frappe/search/full_text_search.py:44-55`):

- It does `set_user("Guest")`, `frappe.local.no_cache = True`, `set_request(GET, path)` and `get_response_content(route)`, a **full uncached page render**.
- It then parses the result with BeautifulSoup and indexes the text of `class_="page_content"`.

### How this plays out for Builder Page

- Builder Page has `index_web_pages_for_search: 1` (`builder_page.json:273`), so **every save of a published page enqueues a background full Guest render**.
- `BuilderPage.on_update` calls `db_set("dynamic_route", …)` on a route change (BP:254-259), which runs `on_change` a second time (`document.py:2018`) and enqueues a second job.
- The rendered Builder HTML has no `page_content` class: `{% block page_content %}` is a Jinja block, not a CSS class, and `grep -c 'class="[^"]*page_content'` on a rendered page returns 0. So that render ends up indexing only the `<title>`.
- `BuilderPage.on_update` and `on_trash` do **not** call `super()` (BP:254-296, BP:352-370). The Google-indexing request and `remove_old_route_from_index` on update, and the index removal on trash, therefore never run for Builder pages. `delete_doc` still calls `clear_cache` (`delete_doc.py:231`).
- `on_change` is not overridden, so the search-index job does run.

### Can a generator skip them for one save?

**There is no Frappe flag for it.** The only built-in skips are:

- `frappe.flags.in_import` for new docs (`clear_cache`, `document.py:1914`)
- `frappe.in_test` (indexing, `website_generator.py:175`)
- `flags.notify_update=False` (realtime only, `document.py:1917`)

The generator controls all of them by overriding methods, which is the intended seam:

```python
class BuilderPage(WebsiteGenerator):
    def clear_cache(self):
        if self.changes_served_output():        # e.g. not a draft_blocks-only autosave
            return super().clear_cache()        # doc cache + route + after_commit/rollback
        Document.clear_cache(self)              # keep: get_cached_doc must not go stale

    def allow_website_search_indexing(self):    # documented override point (website_generator.py:152-155)
        return super().allow_website_search_indexing() and self.changes_served_output()
```

- **`clear_cache()`**: always keep `Document.clear_cache` (`frappe.clear_document_cache`). The renderer reads `frappe.get_cached_doc` (BP:92, `document_page.py:48`), so dropping it would serve stale docs.
- **`allow_website_search_indexing()`**: the comment above it says "Override this method to disable indexing" (`website_generator.py:152-155`). Overriding `update_website_search_index` or `on_change` works too.
- **Disable for all saves**: unset `index_web_pages_for_search` on the DocType.
- **A per-save opt-out**: write it as a `self.flags.<name>` check inside these overrides.
- **`doc.db_set` / `frappe.db.set_value`**: these bypass `clear_cache` but not `on_change`. A `frappe.db.set_value` call bypasses both, but skips all controller logic too.

## 5. Production serving (bench nginx template)

`bench setup nginx` renders `bench/config/templates/nginx.conf` with `sites_path = <bench>/sites` (`bench/config/nginx.py:17-40`).

| Path | Who serves it | Headers |
|---|---|---|
| **Server-wide** | — | `root {{ sites_path }}` (`nginx.conf:29`). `add_header` X-Frame-Options, Strict-Transport-Security, X-Content-Type-Options, X-XSS-Protection, Referrer-Policy (`:51-55`). gzip is on, level 5, `gzip_proxied any`, `gzip_vary on`, with a list of text, JS, JSON, SVG and font types; `text/html` is always compressed (`:139-163`). |
| **`/assets/...`** | nginx from `sites/assets` with `try_files $uri =404`, so it never reaches Python (`:57-60`) | `Cache-Control: max-age=31536000`, with no `public` and no `immutable`. **Because this location has its own `add_header`, the server-level security headers are not inherited** (nginx: add_header directives "are inherited from the previous configuration level if and only if there are no `add_header` directives defined on the current level"). ETag and Last-Modified come from nginx defaults (`etag on`, `if_modified_since exact`), so revalidation gets a 304. |
| **`/files/...`** (public files) | `location /` → `try_files /<site>/public/$uri @webserver` (`:78-90`). nginx serves anything under `sites/<site>/public/`, including Builder's `/files/page_scripts|page_styles/...`. | **No Cache-Control**, so browsers fall back to heuristic freshness. Inherits the server-level security headers. ETag and Last-Modified are set and a 304 works. `.htm`, `.html`, `.svg` and `.xml` under `/files/` get `Content-disposition: attachment` (`:84-87`), which again drops the inherited security headers. A missing file falls through to Python. |
| **App `www` files** (`/builder_assets/...`, `/tokens.css`-style pages) | Not on disk under `sites/<site>/public`, so `@webserver` proxies to gunicorn (`:92-103`). Then `PathResolver`: custom renderers first (`BuilderPageRenderer.can_render` runs its lookups), then `StaticPage` (`path_resolver.py:69-83`). | `StaticPage` serves **binary files only**: it skips css, html, js, json, md, py, txt and xml, and requires `is_binary_file` (`static_page.py:12-55`). It streams the file with a guessed mimetype and sets **no Cache-Control, ETag or Last-Modified** (`:57-62`). So it gets `no-store,no-cache,must-revalidate,max-age=0` (`app.py:267`) plus the **5 Guest Set-Cookies**. Observed on `/builder_assets/Form%202/form-2.png`. Text files such as `tokens.css` render as Python `www` pages (TemplatePage / `.py` context). |
| **Rendered pages** | `@webserver` → gunicorn → Frappe | As in §2. **The template has no `proxy_cache`**, so nginx never caches upstream responses. Frappe's Redis page cache is the only server-side HTML cache, and `public` / `s-maxage` only helps a CDN or proxy in front of nginx. Also, `location /` 301-redirects a trailing `/` and `.html` (`:80-82`). |

Dev server, for contrast: `bench serve` wraps the app in Werkzeug `SharedDataMiddleware` for `/assets` and `StaticDataMiddleware` for `/files` (`frappe/app.py:594-595, 629-636`; `frappe/middlewares.py:14-44`). These send `Cache-Control: max-age=43200, public` plus an ETag (`werkzeug/middleware/shared_data.py:112, 259-273`; observed on `/assets/builder/reset.css`).

## 6. Conditional requests (ETag / 304)

- **Frappe: none for rendered pages.** Searching `frappe/**/*.py` for `etag`, `make_conditional`, `If-None-Match` or `304` finds only Google Contacts and Calendar sync code. Nothing in `website/`, `app.py` or `utils/response.py` matches. `build_response` sets only `X-Page-Name`, `X-From-Cache` and `Link` (`utils.py:574-589`). `StaticPage` sets nothing either (`static_page.py:57-62`).
  - Observed: a request with `If-None-Match` returns `200` with no ETag.
  - Since the default is `no-store`, a browser wouldn't even store the page to revalidate it.
- **Seam: Werkzeug gives a renderer everything it needs.**
  - `Response.add_etag(overwrite=False, weak=False)` hashes the body with SHA-1 (`werkzeug/wrappers/response.py:778-786`).
  - `Response.make_conditional(request)` sets 304, or 412 for `If-Match`, on GET and HEAD when `is_resource_modified` is false (`:705-776`).
  - If-None-Match uses the **weak** comparison function (`werkzeug/sansio/http.py:79-84`). This matters because nginx turns strong ETags into weak ones when it modifies a response with gzip ("strong ones are changed to weak", nginx 1.7.3 changelog).
  - A 304 or HEAD sends an empty body (`wrappers/response.py:536-540`).
- **Where to compute it.** In `render()`, after `add_csrf_token`, because logged-in sessions inject a per-session token:

  ```python
  response = self.build_response(html)
  response.add_etag()                      # or set_etag(stored hash) to avoid hashing per hit
  response.make_conditional(frappe.request)
  ```

  An `after_request` hook (`app.py:182-187`, run before `process_response`) could do the same for every response. The page also needs a Cache-Control that permits storage, e.g. `private,max-age=0,must-revalidate` or `no-cache`, not `no-store`.
- **Limits.**
  - A 304 saves bytes and client work, but the request floor stays: `init_request`, session, `can_render`, the cache read.
  - Builder's random `fb-<hash>` class names (background doc §3) mean two renders of the same page produce different ETags. ETags should therefore come from the cached HTML, e.g. stored next to it in Redis, not from fresh renders.
- `/assets` and `/files` already support conditional requests in production through nginx's default `etag on` and `if_modified_since exact`.
