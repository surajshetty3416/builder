"""Getting started screenshots. One @shot per frame, named <slug>-<n>."""

import io

from PIL import Image

from capture import (
	BREAKPOINT_BAR,
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	VIEWPORT,
	annotate,
	grab,
	open_dashboard,
	open_editor,
	open_template_group,
	open_templates,
	save,
	select_block,
	settle,
	shot,
	show_only_breakpoint,
)


@shot("getting-started", "install-1")
def desk(page):
	page.goto(f"{SITE}/app")
	settle(page, 2500)
	save(grab(page), "getting-started", "install-1")


@shot("getting-started", "editor-tour-1")
def dashboard(page):
	open_dashboard(page)
	save(grab(page), "getting-started", "editor-tour-1")


@shot("getting-started", "editor-tour-2")
def editor_annotated(page):
	open_editor(page)
	markers = [
		(f"{TOOLBAR} .left-3", 60, 18),
		(f"{TOOLBAR} > div:nth-child(2)", -22, 18),
		(f"{TOOLBAR} .right-3", -14, 18),
		(LEFT_PANEL, 28, 18),
		(".canvas", 12, 12),
		(RIGHT_PANEL, 18, 24),
	]
	save(annotate(page, grab(page), markers), "getting-started", "editor-tour-2")


@shot("getting-started", "editor-tour-3")
def toolbar(page):
	open_editor(page)
	save(grab(page, TOOLBAR), "getting-started", "editor-tour-3")


@shot("getting-started", "editor-tour-4")
def insert_panel(page):
	open_editor(page)
	page.locator(LEFT_PANEL).locator("button").first.click()
	settle(page, 1000)
	save(grab(page, LEFT_PANEL, height=640), "getting-started", "editor-tour-4")


@shot("getting-started", "editor-tour-5")
def properties_panel(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	save(grab(page, RIGHT_PANEL, height=640), "getting-started", "editor-tour-5")


@shot("getting-started", "editor-tour-6")
def settings_dialog(page):
	open_editor(page)
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	save(grab(page, DIALOG), "getting-started", "editor-tour-6")


@shot("getting-started", "templates-1")
def template_gallery(page):
	open_templates(page)
	save(grab(page, DIALOG), "getting-started", "templates-1")


@shot("getting-started", "templates-2")
def template_group(page):
	open_template_group(page)
	save(grab(page, DIALOG), "getting-started", "templates-2")


@shot("getting-started", "templates-3")
def template_preview(page):
	open_template_group(page)
	page.locator(DIALOG).get_by_text("Landing", exact=True).hover()
	page.get_by_role("button", name="Preview").first.click()
	settle(page, 2500)
	save(grab(page, DIALOG), "getting-started", "templates-3")


@shot("getting-started", "first-site-2")
def edit_text(page):
	open_editor(page)
	page.locator(".canvas [data-block-id]", has_text="Bring something").last.dblclick(force=True)
	settle(page, 800)
	save(grab(page), "getting-started", "first-site-2")


@shot("getting-started", "first-site-3")
def image_options(page):
	open_editor(page)
	page.locator(".canvas img").first.click(force=True)
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, from_text="Image Options", height=185), "getting-started", "first-site-3")


@shot("getting-started", "first-site-4")
def button_style(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	page.locator(RIGHT_PANEL).get_by_text("Style", exact=True).first.evaluate("el => el.scrollIntoView({block: 'start'})")
	page.locator(RIGHT_PANEL).evaluate("el => el.scrollBy(0, -64)")
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Style", height=380), "getting-started", "first-site-4")


@shot("getting-started", "first-site-5")
def mobile_breakpoint(page):
	open_editor(page)
	show_only_breakpoint(page, -1)
	save(grab(page), "getting-started", "first-site-5")


@shot("getting-started", "first-site-6")
def publish_menu(page):
	open_editor(page)
	page.locator(TOOLBAR).locator("button").last.click()
	settle(page, 800)
	clip = {"x": VIEWPORT["width"] - 460, "y": 0, "width": 460, "height": 220}
	save(Image.open(io.BytesIO(page.screenshot(clip=clip))), "getting-started", "first-site-6")
