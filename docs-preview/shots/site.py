"""Site screenshots. One @shot per frame, named <slug>-<n>.

Every frame opens the Global group of the Settings dialog from the dashboard
sidebar. Frames that need state (a redirect, view tracking on) add it through
the API, capture, and remove it inside the same shot, so the fixture's
Builder Settings, Website Settings and Website Route Redirect rows end as found.
"""

from capture import (
	DIALOG,
	RIGHT_PANEL,
	TOOLBAR,
	api,
	grab,
	open_dashboard,
	open_editor,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "site"
PANE = f"{DIALOG} div.flex-1"
SCRATCH_REDIRECT = {"source": "/spring-offer", "target": "/spring-sale", "redirect_http_status": "301"}


def open_site_settings(page, pane=None):
	open_dashboard(page)
	page.get_by_text("Settings", exact=True).first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	if pane:
		page.locator(DIALOG).get_by_role("button", name=pane).first.click()
		settle(page, 1500)


def set_view_tracking(page, enabled):
	api(page, "put", "Website Settings/Website Settings", data={"enable_view_tracking": 1 if enabled else 0})


def redirect_names(page):
	rows = api(page, "get", "Website Route Redirect", params={"filters": '[["source","=","/spring-offer"]]'})
	return [row["name"] for row in rows]


def remove_scratch_redirect(page):
	for name in redirect_names(page):
		api(page, "delete", f"Website Route Redirect/{name}")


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
	open_editor(page, "About")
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
	set_view_tracking(page, False)
	open_site_settings(page, "Analytics")
	save(grab(page, DIALOG, height=600), SECTION, "analytics-1")


@shot(SECTION, "analytics-2")
def overview(page):
	set_view_tracking(page, True)
	try:
		open_site_settings(page, "Analytics")
		page.wait_for_selector("text=Unique Visitors")
		settle(page, 2000)
		save(grab(page, DIALOG, height=600), SECTION, "analytics-2")
	finally:
		set_view_tracking(page, False)


@shot(SECTION, "analytics-3")
def track_clicks(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	page.locator(RIGHT_PANEL).get_by_text("Track Clicks", exact=True).scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Link", height=165), SECTION, "analytics-3")
