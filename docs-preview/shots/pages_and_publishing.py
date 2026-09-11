"""Pages and publishing screenshots. One @shot per frame, named <slug>-<n>.

Frames are shot on the Quill template group. Folder and version frames need state,
so they copy Quill pages into the folder "Docs reshoot pages-and-publishing" on
first use. Run the "pages-and-publishing-cleanup" shot last to remove them.
"""

import io
import json

from PIL import Image

from capture import (
	DIALOG,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	VIEWPORT,
	grab,
	open_dashboard,
	open_editor,
	save,
	settle,
	shot,
)

SECTION = "pages-and-publishing"
GROUP = "Quill"
FOLDER = "Docs reshoot pages-and-publishing"
VERSIONS = "Docs pages-and-publishing versions"
DETAIL = "Docs pages-and-publishing detail"
LAUNCH = "Docs pages-and-publishing launch"
CONTENT = ".flex.h-screen > div.flex-1"


def csrf_token(page):
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=All Pages")
	return page.evaluate("window.csrf_token")


def api(page, endpoint, **kwargs):
	headers = {"X-Frappe-CSRF-Token": csrf_token(page)}
	response = page.request.post(f"{SITE}/api/method/{endpoint}", data=kwargs, headers=headers)
	body = response.json()
	if not response.ok:
		raise RuntimeError(body.get("exception") or body)
	return body.get("message")


def names(page, doctype, **filters):
	rows = api(page, "frappe.client.get_list", doctype=doctype, filters=filters, limit_page_length=100)
	return [row["name"] for row in rows]


def set_value(page, name, **values):
	return api(page, "frappe.client.set_value", doctype="Builder Page", name=name, fieldname=values)


def run(page, name, method, **args):
	return api(page, "run_doc_method", dt="Builder Page", dn=name, method=method, args=json.dumps(args))


def scratch_page(page, title, route, source):
	found = names(page, "Builder Page", page_title=title)
	if found:
		return found[0]
	source_name = names(page, "Builder Page", page_title=source, project_folder=GROUP)[0]
	name = api(page, "builder.api.duplicate_page", page_name=source_name)["name"]
	set_value(page, name, page_title=title, route=route, project_folder=FOLDER)
	return name


HEADLINES = ["Considered writing<br>for the patient reader.", "Writing worth<br>the wait.", "Slow reads<br>for fast times."]


def edit_headline(page, name, text):
	doc = page.request.get(f"{SITE}/api/resource/Builder Page/{name}").json()["data"]
	blocks = doc.get("draft_blocks") or doc["blocks"]
	for headline in HEADLINES:
		blocks = blocks.replace(headline, text)
	set_value(page, name, draft_blocks=blocks)


def build_versions(page, name):
	if names(page, "Builder Snapshot", reference_name=name):
		return
	run(page, name, "publish")
	edit_headline(page, name, HEADLINES[1])
	run(page, name, "create_manual_snapshot", label="Before the redesign")
	run(page, name, "publish")
	edit_headline(page, name, HEADLINES[2])


def setup(page):
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		api(page, "frappe.client.insert", doc={"doctype": "Builder Project Folder", "folder_name": FOLDER})
	versions = scratch_page(page, VERSIONS, "docs-pp-versions", "Quill - Latest")
	scratch_page(page, DETAIL, "docs-pp/:slug", "The case for the slow web - Quill")
	scratch_page(page, LAUNCH, "docs-pp-launch", "About - Quill")
	build_versions(page, versions)


def set_view(page, display="grid", type_filter=""):
	page.goto(f"{SITE}/builder")
	page.evaluate(
		"([d, t]) => { localStorage.setItem('displayType', d); localStorage.setItem('typeFilter', t); localStorage.setItem('orderBy', 'creation'); }",
		[display, type_filter],
	)
	open_dashboard(page)


def open_folder(page):
	setup(page)
	set_view(page)
	page.get_by_text(FOLDER, exact=True).first.click()
	settle(page, 1500)


def open_publish_menu(page, title):
	open_editor(page, title, folder=FOLDER)
	page.locator(TOOLBAR).locator("button").last.click()
	settle(page, 800)


def open_version_history(page):
	setup(page)
	open_publish_menu(page, VERSIONS)
	page.get_by_text("Version History", exact=True).click()
	settle(page, 1500)


def open_settings(page, title, pane=None):
	open_editor(page, title, folder=FOLDER)
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	if pane:
		page.locator(DIALOG).get_by_role("button", name=pane).first.click()
		settle(page, 1500)


def clip(page, x, y, width, height):
	return Image.open(io.BytesIO(page.screenshot(clip={"x": x, "y": y, "width": width, "height": height})))


@shot(SECTION, "dashboard-1")
def dashboard_grid(page):
	set_view(page)
	save(grab(page), SECTION, "dashboard-1")


@shot(SECTION, "dashboard-2")
def dashboard_list(page):
	set_view(page, "list")
	save(grab(page, CONTENT, height=520), SECTION, "dashboard-2")


@shot(SECTION, "dashboard-3")
def card_actions(page):
	setup(page)
	set_view(page)
	card = page.locator(".grid-col > a", has_text=VERSIONS).first
	card.hover()
	card.locator("button").first.click()
	settle(page, 800)
	box = card.bounding_box()
	save(clip(page, box["x"] - 10, box["y"] - 10, box["width"] + 240, box["height"] + 200), SECTION, "dashboard-3")


@shot(SECTION, "dashboard-4")
def route_tree(page):
	set_view(page, "tree")
	save(grab(page, CONTENT, height=460), SECTION, "dashboard-4")


@shot(SECTION, "folders-1")
def folder_view(page):
	open_folder(page)
	save(grab(page), SECTION, "folders-1")


@shot(SECTION, "folders-2")
def new_folder_dialog(page):
	set_view(page)
	page.get_by_role("button", name="New folder").click()
	page.wait_for_selector(DIALOG)
	page.locator(DIALOG).locator("input").first.fill("Blog")
	settle(page, 800)
	save(grab(page, DIALOG), SECTION, "folders-2")


@shot(SECTION, "folders-3")
def move_to_folder(page):
	open_folder(page)
	cards = page.locator(".grid-col > a")
	first = cards.filter(has_text=DETAIL).first.bounding_box()
	page.mouse.move(first["x"] + first["width"] / 2, first["y"] + first["height"] / 2)
	page.mouse.down()
	page.wait_for_timeout(600)
	page.mouse.up()
	cards.filter(has_text=LAUNCH).first.click(modifiers=["ControlOrMeta"])
	settle(page, 800)
	page.get_by_role("button", name="Move To Folder").click()
	page.wait_for_selector(DIALOG)
	settle(page, 800)
	save(grab(page), SECTION, "folders-3")


@shot(SECTION, "version-history-1")
def version_panel(page):
	open_version_history(page)
	save(grab(page, RIGHT_PANEL, height=420), SECTION, "version-history-1")


@shot(SECTION, "version-history-2")
def save_version_row(page):
	open_version_history(page)
	page.locator(RIGHT_PANEL).locator("button").nth(1).click()
	page.locator(RIGHT_PANEL).locator("input").first.fill("New masthead")
	settle(page, 600)
	save(grab(page, RIGHT_PANEL, height=420), SECTION, "version-history-2")


@shot(SECTION, "version-history-3")
def version_preview(page):
	open_version_history(page)
	page.locator(RIGHT_PANEL).get_by_text("Before the redesign", exact=True).click()
	settle(page, 1500)
	save(grab(page), SECTION, "version-history-3")


@shot(SECTION, "preview-and-publish-1")
def preview_screen(page):
	setup(page)
	open_editor(page, VERSIONS, folder=FOLDER)
	page.get_by_role("link", name="Preview").click()
	page.wait_for_selector("iframe")
	settle(page, 3000)
	save(grab(page), SECTION, "preview-and-publish-1")


@shot(SECTION, "preview-and-publish-2")
def publish_menu(page):
	setup(page)
	open_publish_menu(page, VERSIONS)
	save(clip(page, VIEWPORT["width"] - 460, 0, 460, 220), SECTION, "preview-and-publish-2")


@shot(SECTION, "preview-and-publish-3")
def unpublish_confirm(page):
	setup(page)
	open_publish_menu(page, VERSIONS)
	page.get_by_text("Unpublish", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 800)
	save(grab(page, DIALOG), SECTION, "preview-and-publish-3")


@shot(SECTION, "page-settings-1")
def settings_general(page):
	setup(page)
	open_settings(page, VERSIONS)
	save(grab(page, DIALOG), SECTION, "page-settings-1")


@shot(SECTION, "page-settings-2")
def settings_code(page):
	setup(page)
	open_settings(page, VERSIONS, "Code")
	save(grab(page, DIALOG), SECTION, "page-settings-2")


@shot(SECTION, "page-settings-3")
def route_popover(page):
	setup(page)
	open_editor(page, DETAIL, folder=FOLDER)
	page.locator(f"{TOOLBAR} > div:nth-child(2)").click()
	page.wait_for_selector("text=URL Variables")
	settle(page, 800)
	save(clip(page, VIEWPORT["width"] / 2 - 220, 0, 440, 340), SECTION, "page-settings-3")


@shot(SECTION, "meta-and-seo-1")
def settings_meta(page):
	setup(page)
	open_settings(page, VERSIONS, "Meta")
	save(grab(page, DIALOG), SECTION, "meta-and-seo-1")


@shot(SECTION, "meta-and-seo-2")
def indexing_switch(page):
	setup(page)
	open_settings(page, VERSIONS)
	page.locator(DIALOG).get_by_text("Prevent search engines from indexing this page").scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Protected Page", height=150), SECTION, "meta-and-seo-2")


@shot(SECTION, "pages-and-publishing-cleanup")
def cleanup(page):
	for title in (VERSIONS, DETAIL, LAUNCH):
		for name in names(page, "Builder Page", page_title=title):
			doc = page.request.get(f"{SITE}/api/resource/Builder Page/{name}").json()["data"]
			api(page, "frappe.client.delete", doctype="Builder Page", name=name)
			# duplicate_page clones the page's client scripts, and deleting the page leaves them behind
			for row in doc["client_scripts"]:
				api(page, "frappe.client.delete", doctype="Builder Client Script", name=row["builder_script"])
	if names(page, "Builder Project Folder", folder_name=FOLDER):
		api(page, "builder.api.delete_folder", folder_name=FOLDER)
	print("scratch state removed")
