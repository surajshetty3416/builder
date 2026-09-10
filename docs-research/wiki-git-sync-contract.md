# Wiki git-sync contract for docs.frappe.io

Research ticket 01, 2026-09-10. Sources: frappe/wiki at `5bba767` (2026-09-09), docs.frappe.io read via frappectl (read-only), GitHub via `gh api`.

## (a) Answer

docs.frappe.io runs Frappe Wiki 3.0.0, whose one-way GitHub-to-wiki engine (`wiki/wiki/git_sync.py`) lets a `Wiki Space` created with `git_synced=1` pull one repo, branch and docs folder over the GitHub REST API. It infers the page tree from the folder (or a `.wiki.json` `sidebar` inside it), strips YAML front matter, imports relative images as Frappe Files, rewrites relative page links, and applies the result as a merge revision, deleting pages no longer in the repo. The space is read-only in the wiki; "Edit" opens GitHub. Triggers are manual "Sync now" and a signed GitHub App `push` webhook; no scheduled poll exists. The GitHub App `wiki-sync-docs-frappe-io` is already configured on the site, but no space is git-synced today and no Frappe product feeds docs from a repo; Builder would be the first. The existing Builder space cannot be flipped (the flag is immutable) and group folders always add a URL segment, so today's flat `builder/<page>` URLs need a plan.

## (b) The contract for `docs/` in frappe/builder

Folder layout (inference mode, `build_nodes`):
- [ ] `Wiki Space.docs_subdir` = `docs` (create-dialog default). Only blobs under `docs/` are read; the whole repo tree is fetched once (`_fetch_tree`; aborts if GitHub truncates at >100k entries; builder has 757).
- [ ] Every `.md`/`.mdx` becomes a page; every folder becomes a group; nested folders nest. Any path segment starting with `.` is skipped.
- [ ] `README.md`/`index.md` (case-insensitive) is the landing content of its folder, not a page. `docs/index.md` becomes the root-group body served at `/builder`.
- [ ] `.mdx` is accepted but not transformed (JSX renders as text).

Filename to route (`_sync_to_live.resolve_route`):
- [ ] `route = builder/<group-slug>/.../<page-slug>`. Slug = front-matter `slug`, else the path segment (filename minus extension, folder name), passed through `frappe.website.utils.cleanup_page_name` (lowercase, non-alphanumerics stripped, spaces/underscores to `-`, 140 chars). Example: `docs/get-started/introduction.md` -> `builder/get-started/introduction`.
- [ ] Groups always add a segment, in both inference and `.wiki.json` mode (`test_deeply_nested_long_route_syncs`, `test_wiki_config_drives_live_tree_order_and_titles`).
- [ ] Route collisions get `-2`, `-3` suffixes, assigned in `source_path` order (deterministic).
- [ ] Identity is `(space, source_path)`; renaming or moving a file is delete + add (feedback/revisions lost).

Front matter (`strip_front_matter`, `FRONT_MATTER_PATTERN`):
- [ ] Leading `---` YAML block on line 1 (BOM ok), closed by `---` or `...`. Malformed or non-mapping YAML is left in the body.
- [ ] `title`: page title (else first `# H1`, else humanised filename).
- [ ] `slug`: overrides the path segment.
- [ ] `sidebar_position` | `nav_order` | `weight` | `order`: numeric sibling order, lower first; unordered siblings sort alphabetically by filename after ordered ones.
- [ ] `published` | `is_published` | `draft`: `draft: true` unpublishes.
- [ ] Every other key is discarded. `description` is NOT mapped to `meta_description` (`Wiki Revision Item` has no meta fields), so `.md` output and llms.txt lose it.

Example:
```yaml
---
title: Data Script
slug: data-script
sidebar_position: 1
---
```

Images and attachments (`_rewrite_image_links`, `_import_repo_image`):
- [ ] Markdown `![alt](relative/path.png)` resolved against the file's directory; must exist in the tree with extension `.png .jpg .jpeg .gif .svg .webp .bmp .avif`. Imported once per blob SHA as a public File `gitimg-<sha>.<ext>` attached to the Wiki Space, converted to WebP (site setting `auto_convert_images_to_webp` = 1), link rewritten to `/files/...`.
- [ ] Not imported: `<img src>` HTML, PDFs/videos/any non-image, `.mdx` imports. Absolute URLs, `data:` and `/files/` are left alone. No garbage collection of unused Files.
- [ ] Relative page links `[x](../guide/page.md#frag)` are rewritten to `/builder/guide/page#frag` when the target is synced; otherwise untouched (`_rewrite_internal_links`).

Sidebar ordering and grouping:
- [ ] Default: folder tree + front-matter order (above). Group title = its landing file's `title`/H1, else humanised folder name.
- [ ] Optional `docs/.wiki.json` (`load_wiki_config`, `build_nodes_from_config`); when it has a `sidebar` list it is authoritative: only listed files sync, document order is the order, `label` beats front-matter title. Entries: `"intro.md"`, `{"label": "Intro", "page": "intro.md"}`, `{"label": "Guides", "items": [...]}`, `{"label": "Reference", "autogenerate": {"directory": "reference"}}`. File-less groups get no landing and no "Edit on GitHub". Malformed JSON aborts the sync.

Sync trigger and auth:
- [ ] Manual: `WikiSpace.sync_now` (needs write on the space) enqueues `wiki.wiki.git_sync.sync_space` on the `long` queue; the frontend fires a silent first sync on first open (`stores/space.js`).
- [ ] Webhook: GitHub App `push` -> `POST /api/method/wiki.api.github.webhook` (guest). `WikiGitHubWebhookLog.validate` verifies `X-Hub-Signature-256` against `Wiki Settings.github_webhook_secret`; `handle_events` -> `_spaces_for_push(repo_full_name, branch)` exact match -> `sync_space(trigger="Webhook")`. Duplicate delivery ids ack without re-running. Unchanged head SHA logs "No Change".
- [ ] Scheduled: not implemented. `scheduler_events` is fully commented out in `wiki/hooks.py`; spec lists "Scheduler poller (cron fallback)" under Deferred. The Sync Log `trigger` field has a `Scheduled` option nothing sets.
- [ ] Auth: a GitHub App (credentials in Wiki Settings) with `contents:read`, `metadata:read`, event `push`. Each run mints a short-lived installation token (`installation_access_token(space.github_installation_id)`); nothing long-lived is stored per space. The space creator connects their GitHub account (user OAuth, `Wiki GitHub Connection`) and picks installation -> repo -> branch -> docs folder in `NewSpaceDialog.vue`.
- [ ] `git_synced` is immutable after insert (`validate_git_synced_immutable`). Synced spaces reject Change Requests, reorders and document writes (`assert_space_writable`, `wiki_document_has_permission`). Reader "Edit" links to `https://github.com/<repo>/edit/<branch>/<source_path>` (`build_github_edit_url`).
- [ ] Every run logs one `Wiki Git Sync Log` row (status, trigger, commit SHA, change counts, error).

## (c) Live Builder space today

- Site: wiki `3.0.0` on frappe `17.0.0-dev`; 38 Wiki Spaces, none with `git_synced=1`; zero `Wiki Git Sync Log` rows.
- Builder space `tbh1qi2h6a`: route `builder`, `git_synced=0`, published, in switcher (order 5), `allow_contributions=1`, root group `10djbkqtgv` "Builder [Root Group]".
- Tree (Wiki Document): group Get Started `builder/get-started` -> Introduction `builder/introduction`, Learning Resources `builder/setting-up`; group Scripting `builder/scripting` -> Data Script `builder/data-script`, External Editor `builder/external-editor`. All `source_path` null. Leaves sit flat under `builder/` despite the groups, which git sync will not reproduce. Three legacy `Wiki Page` rows remain.
- `.md` endpoint: `WikiDocument.as_markdown` emits `title` (meta_title or title), `description` (meta_description), `space`, `url`, `updated` (modified date), JSON-quoted, empty keys omitted.
- GitHub App configured: id `4725945`, client `Iv23lifsm5YOPGxYH3GN`, install link `https://github.com/apps/wiki-sync-docs-frappe-io/installations/new`, all three secrets set.
- One `Wiki GitHub Connection`: `faris@erpnext.com` (2026-08-26; access token expired after 8h, refresh token valid to 2027-02-26).
- Webhook log: `installation created` 2026-08-26 for user account `netchampfaris`, repository `netchampfaris/frappe` only, permissions contents/metadata read, events push; nine later `push` deliveries from that repo (branches `docs-vitepress-rebuild`, `forge/storage-v2`), signature-verified, `synced_spaces` null. That branch's `docs/` is a VitePress project, a separate Framework-docs experiment.
- Other products: no Frappe product space is repo-fed. `frappe/crm` docs/ has one file, `insights` and `gameplan` docs/ hold internal plans/ADRs, `press` docs/ is VitePress; `helpdesk`, `hrms`, `lms`, `drive`, `frappe`, `wiki`, `builder` have no `docs/`.

## (d) Blockers and unknowns

1. The existing Builder space cannot be switched on: `git_synced` is creation-time only. Options: create a new synced space at a temp route and use `update_routes` to swap, or delete and recreate `builder` (5 pages, feedback/revisions lost). A DB-level flip bypasses validation and is unsupported.
2. App installation: `wiki-sync-docs-frappe-io` is installed only on the `netchampfaris` user account. A frappe org owner must install it on github.com/frappe and grant `frappe/builder`; the App webhook then delivers pushes automatically. Unknown: whether any org install already exists (not visible via the site or `gh` without org admin).
3. The space creator needs a connected GitHub account on docs.frappe.io plus Wiki Space create/write permission.
4. One exact branch is tracked; webhook matches `repo + branch`. Choose `develop` (Builder default) or a dedicated docs branch; pushes elsewhere are ignored.
5. URL continuity: groups add a segment, so today's `builder/introduction` becomes `builder/get-started/introduction` unless pages are top-level. Old URLs need Website Route Redirects or a flat layout.
6. No meta description/title/image from the repo (front matter beyond title/slug/order/published is dropped). Needs a wiki change to map `description`.
7. Attachments limited to Markdown images; no PDFs, no `<img>`, no GC; imported images are public.
8. No scheduled fallback; a missed webhook needs "Sync now" or GitHub redelivery. Every run re-fetches every `.md` blob; fine at Builder's scale.
9. The sync path has never run on the live site (zero logs); its webhook endpoint is assumed to be `/api/method/wiki.api.github.webhook` (deliveries arrive and verify).

## (e) Sources

frappe/wiki `5bba767` (scratchpad clone):
- `wiki/wiki/git_sync.py`: `sync_space`, `_fetch_tree`, `build_nodes`, `strip_front_matter`, `_front_matter_*`, `_ORDER_KEYS`, `load_wiki_config`, `build_nodes_from_config`, `_sync_to_live` (`resolve_route`, `_order_key`), `_rewrite_image_links`, `_import_repo_image`, `_rewrite_internal_links`, `build_github_edit_url`, `_finalize_sync_log`, module constants.
- `wiki/api/github.py`: `installation_access_token`, `build_app_manifest`, `webhook`, `_verify_signature`, `_spaces_for_push`.
- `wiki/wiki/doctype/wiki_space/wiki_space.py`: `validate_git_synced_immutable`, `sync_now`; `wiki_space.json` git fields.
- `wiki/wiki/doctype/wiki_github_webhook_log/wiki_github_webhook_log.py`: `validate`, `handle_events`, `_enqueue_branch_sync`.
- `wiki_git_sync_log.json`, `wiki_github_connection.json`, `wiki_settings.json` (GitHub App tab), `wiki/frappe_wiki/doctype/wiki_revision_item/wiki_revision_item.json`.
- `wiki/permissions.py`: `is_git_synced_space`, `assert_space_writable`, `wiki_document_has_permission`.
- `wiki/frappe_wiki/doctype/wiki_document/wiki_document.py`: `as_markdown`, `get_edit_link`, `_can_show_edit`.
- `wiki/hooks.py` lines 150-170 (scheduler commented out).
- `frontend/src/components/NewSpaceDialog.vue`, `frontend/src/stores/space.js` (`syncNow`, first-sync watch).
- `specs/github_one_way_sync.md` (TB1-TB10, Deferred), `specs/llms_txt_and_markdown_endpoints.md`.
- `wiki/wiki/test_git_sync.py`: `test_front_matter_ordering_sorts_siblings`, `test_wiki_config_drives_live_tree_order_and_titles`, `test_deeply_nested_long_route_syncs`, `test_colliding_slugs_get_unique_routes`.
- frappe `frappe/website/utils.py`: `cleanup_page_name`.

docs.frappe.io (frappectl, read-only, 2026-09-10): `Wiki Space` `tbh1qi2h6a`; `Wiki Document` children of `10djbkqtgv`, `10dn4avk1r`, `10d5jgihj9`; `Wiki Page` route like `builder%`; `Wiki Git Sync Log`; `Wiki GitHub Connection`; `Wiki GitHub Webhook Log` `3d465c40-a146-11f1-96c8-0f928f998441`; `Wiki Settings`; `frappe.utils.change_log.get_versions`.

GitHub (`gh api`): `repos/frappe/builder/git/trees/develop?recursive=1`; `repos/frappe/<app>/contents/docs` for the apps listed in (c); `repos/netchampfaris/frappe/contents/docs?ref=docs-vitepress-rebuild`.
