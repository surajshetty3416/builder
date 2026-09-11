"""Site screenshots. One @shot per frame, named <slug>-<n>.

Most frames open a pane of the Global group from the dashboard sidebar. Frames
that need state (a redirect, view tracking on) add it through the API, capture,
and restore it inside the same shot, so the fixture's Builder Settings, Website
Settings and Website Route Redirect rows end as found. The two frames that show a
page use a copy of the Nook home page in the folder "Docs reshoot site", made on
first use; run "site-cleanup" last to remove it.
"""

import json

from capture import (
	DIALOG,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	api,
	grab,
	open_dashboard,
	open_editor,
	save,
	settle,
	shot,
)

SECTION = "site"
GROUP = "Nook"
FOLDER = "Docs reshoot site"
SCRATCH = "Docs site Nook"
NOOK_HOME = "Nook - A six-room stay"
PANE = f"{DIALOG} div.flex-1"
SCRATCH_REDIRECT = {"source": "/rooms-old", "target": "/rooms", "redirect_http_status": "301"}


def call(page, endpoint, **kwargs):
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=Home")
	headers = {"X-Frappe-CSRF-Token": page.evaluate("window.csrf_token || ''")}
	response = page.request.post(f"{SITE}/api/method/{endpoint}", data=kwargs, headers=headers)
	body = response.json()
	if not response.ok:
		raise RuntimeError(body.get("exception") or body)
	return body.get("message")


def names(page, doctype, **filters):
	rows = call(page, "frappe.client.get_list", doctype=doctype, filters=filters, limit_page_length=100)
	return [row["name"] for row in rows]


def scratch_page(page):
	"""Copy the Nook home page into the scratch folder; reused if it exists."""
	found = names(page, "Builder Page", page_title=SCRATCH, project_folder=FOLDER)
	if found:
		return found[0]
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "frappe.client.insert", doc=json.dumps({"doctype": "Builder Project Folder", "folder_name": FOLDER}))
	source_name = names(page, "Builder Page", page_title=NOOK_HOME, project_folder=GROUP)[0]
	doc = call(page, "builder.api.duplicate_page", page_name=source_name)
	# a cloned script keeps the source's file, so deleting the clone later would delete the Nook page's file
	for row in doc["client_scripts"]:
		call(page, "frappe.client.set_value", doctype="Builder Client Script", name=row["builder_script"], fieldname={"public_url": ""})
	call(page, "frappe.client.set_value", doctype="Builder Page", name=doc["name"], fieldname={"page_title": SCRATCH, "project_folder": FOLDER})
	return doc["name"]


def open_site_settings(page, pane=None):
	open_dashboard(page)
	page.get_by_text("Settings", exact=True).first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	if pane:
		page.locator(DIALOG).get_by_role("button", name=pane).first.click()
		settle(page, 1500)


def view_tracking(page):
	return api(page, "get", "Website Settings/Website Settings").get("enable_view_tracking") or 0


def set_view_tracking(page, enabled):
	api(page, "put", "Website Settings/Website Settings", data={"enable_view_tracking": 1 if enabled else 0})


def remove_scratch_redirect(page):
	rows = api(page, "get", "Website Settings/Website Settings").get("route_redirects") or []
	for row in rows:
		if row["source"] == SCRATCH_REDIRECT["source"]:
			api(page, "delete", f"Website Route Redirect/{row['name']}")


@shot(SECTION, "site-settings-1")
def general_pane(page):
	open_site_settings(page)
	save(grab(page, DIALOG, height=600), SECTION, "site-settings-1")


@shot(SECTION, "domains-1")
def domains_pane(page):
	open_site_settings(page, "Domains")
	save(grab(page, DIALOG, height=600), SECTION, "domains-1")


@shot(SECTION, "redirects-1")
def redirects_pane(page):
	remove_scratch_redirect(page)
	api(
		page,
		"post",
		"Website Route Redirect",
		data={**SCRATCH_REDIRECT, "parenttype": "Website Settings", "parentfield": "route_redirects", "parent": "Website Settings"},
	)
	try:
		open_site_settings(page, "Redirects")
		page.locator(DIALOG).get_by_text(SCRATCH_REDIRECT["source"], exact=True).wait_for()
		settle(page, 500)
		save(grab(page, DIALOG, height=600), SECTION, "redirects-1")
	finally:
		remove_scratch_redirect(page)


@shot(SECTION, "redirects-2")
def add_redirect_dialog(page):
	open_site_settings(page, "Redirects")
	page.locator(DIALOG).get_by_text("Add Redirect", exact=True).first.click()
	page.wait_for_selector("text=Examples")
	page.get_by_text("Advanced", exact=True).click()
	page.wait_for_selector("text=Redirect status")
	settle(page, 800)
	save(grab(page, "[role='dialog']:has-text('Examples')", padding=0), SECTION, "redirects-2")


@shot(SECTION, "robots-indexing-1")
def robots_pane(page):
	open_site_settings(page, "Robots")
	save(grab(page, DIALOG, height=600), SECTION, "robots-indexing-1")


@shot(SECTION, "robots-indexing-2")
def indexing_switch(page):
	scratch_page(page)
	open_editor(page, SCRATCH, folder=FOLDER)
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 3000)
	page.locator(DIALOG).get_by_text("Disable Indexing", exact=True).first.evaluate("el => el.scrollIntoView()")
	settle(page, 500)
	save(grab(page, PANE, from_text="Protected Page", height=150), SECTION, "robots-indexing-2")


@shot(SECTION, "users-1")
def users_pane(page):
	open_site_settings(page, "Users")
	save(grab(page, DIALOG, height=600), SECTION, "users-1")


@shot(SECTION, "users-2")
def invite_dialog(page):
	open_site_settings(page, "Users")
	page.locator(DIALOG).get_by_role("button", name="Invite").first.click()
	page.wait_for_selector("text=Email addresses")
	settle(page, 800)
	save(grab(page, "[role='dialog']:has-text('Email addresses')"), SECTION, "users-2")


@shot(SECTION, "analytics-1")
def tracking_off(page):
	found = view_tracking(page)
	set_view_tracking(page, False)
	try:
		open_site_settings(page, "Analytics")
		save(grab(page, DIALOG, height=600), SECTION, "analytics-1")
	finally:
		set_view_tracking(page, found)


@shot(SECTION, "analytics-2")
def overview(page):
	found = view_tracking(page)
	set_view_tracking(page, True)
	try:
		open_site_settings(page, "Analytics")
		page.wait_for_selector("text=Unique Visitors")
		settle(page, 2000)
		save(grab(page, DIALOG, height=600), SECTION, "analytics-2")
	finally:
		set_view_tracking(page, found)


@shot(SECTION, "analytics-3")
def track_clicks(page):
	scratch_page(page)
	open_editor(page, SCRATCH, folder=FOLDER)
	# the footer component repeats the label, so pick the outro's pill
	outro = page.locator(".canvas [data-block-id]").filter(has_text="One long table").filter(has_text="Reserve a room").last
	pill = outro.locator("[data-block-id]", has_text="Reserve a room").last
	page.mouse.move(760, 500)
	for _ in range(10):
		if pill.bounding_box()["y"] < 700:
			break
		page.mouse.wheel(0, 300)
		page.wait_for_timeout(400)
	settle(page, 800)
	pill.click(force=True)
	page.wait_for_timeout(500)
	page.locator(RIGHT_PANEL).get_by_text("Track Clicks", exact=True).scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Link", height=165), SECTION, "analytics-3")


@shot(SECTION, "site-cleanup")
def cleanup(page):
	"""Delete the scratch page, the client scripts duplicate_page cloned, and the folder. Run last."""
	pages = names(page, "Builder Page", project_folder=FOLDER)
	for name in pages:
		doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
		call(page, "frappe.client.delete", doctype="Builder Page", name=name)
		# blank public_url again before deleting, so a clone that still shares a Nook file cannot delete it
		for row in doc["client_scripts"]:
			script = row["builder_script"]
			if names(page, "Builder Client Script", name=script):
				call(page, "frappe.client.set_value", doctype="Builder Client Script", name=script, fieldname={"public_url": ""})
				call(page, "frappe.client.delete", doctype="Builder Client Script", name=script)
	if names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "builder.api.delete_folder", folder_name=FOLDER)
	print(f"deleted {len(pages)} scratch pages")
