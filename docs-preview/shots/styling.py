"""Styling screenshots. One @shot per frame, named <slug>-<n>.

Selections use the Fronds Home page read-only. Frames that need a changed
style use scratch copies of Home in the folder "Docs styling"; `cleanup`
deletes them.
"""

import io
import json

from PIL import Image

from capture import (
	BREAKPOINT_BAR,
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	VIEWPORT,
	api,
	grab,
	open_editor,
	page_name,
	save,
	select_block,
	settle,
	shot,
	show_only_breakpoint,
)

SECTION = "styling"
FOLDER = "Docs styling"
CANVAS = "[data-builder-canvas]"
DESKTOP = ".canvas[data-breakpoint='desktop']"
TOKEN_POPUP = "#popovers div.shadow-2xl:has-text('Design Tokens')"
DROPDOWN = "[role='menu']"


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def home_blocks(page):
	doc = api(page, "get", f"Builder Page/{page_name(page, 'Home')}")
	return json.loads(doc.get("draft_blocks") or doc["blocks"])


def find_blocks(blocks, predicate, found=None):
	found = [] if found is None else found
	for block in blocks:
		if predicate(block):
			found.append(block)
		find_blocks(block.get("children", []), predicate, found)
	return found


def named(blocks, name):
	return find_blocks(blocks, lambda b: b.get("blockName") == name)[0]


def scratch_page(page, title, blocks):
	"""Create (or reuse) a scratch page titled `Docs styling <title>`."""
	ensure_folder(page)
	full_title = f"{FOLDER} {title}"
	existing = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": full_title})})
	if existing:
		return existing[0]["name"]
	doc = api(
		page,
		"post",
		"Builder Page",
		data={"page_title": full_title, "project_folder": FOLDER, "blocks": json.dumps(blocks)},
	)
	return doc["name"]


def open_page(page, name):
	page.goto(f"{SITE}/builder/page/{name}")
	page.wait_for_selector(".canvas [data-block-id]")
	settle(page, 2000)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def select_layer(page, block_id):
	"""Select a container through the Layers tab; the tree only lists a block once its parent is open."""
	page.locator(f"[data-block-layer-id='{block_id}'] .layer-label").first.click()
	settle(page, 800)


def select_container(page, text_inside, block_id):
	"""Select a text block inside the container so its layer row exists, then click that row."""
	select_block(page, text_inside)
	select_layer(page, block_id)


def scroll_panel_to(page, label):
	panel = page.locator(RIGHT_PANEL)
	panel.get_by_text(label, exact=True).first.evaluate("el => el.scrollIntoView({block: 'start'})")
	panel.evaluate("el => el.scrollBy(0, -64)")
	settle(page, 500)


def panel_crop(page, label, height):
	scroll_panel_to(page, label)
	return grab(page, RIGHT_PANEL, from_text=label, height=height)


def property_row(page, label):
	return page.locator(RIGHT_PANEL).locator("[data-property]", has=page.get_by_text(label, exact=True)).first


def clip_around(page, x, y, width, height):
	clip = {
		"x": max(min(x, VIEWPORT["width"] - width), 0),
		"y": max(min(y, VIEWPORT["height"] - height), 0),
		"width": width,
		"height": height,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=clip)))


def open_settings_group(page, label, index):
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	page.locator(DIALOG).get_by_text(label, exact=True).nth(index).click()
	settle(page, 1200)


def setting_crop(page, label):
	box = page.locator(DIALOG).get_by_text(label, exact=True).first.bounding_box()
	return clip_around(page, box["x"] - 24, box["y"] - 20, 760, 88)


# How the properties panel works


@shot(SECTION, "properties-panel-1")
def panel_overview(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	save(grab(page, RIGHT_PANEL, height=720), SECTION, "properties-panel-1")


@shot(SECTION, "properties-panel-2")
def label_dropdown(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	scroll_panel_to(page, "Style")
	row = property_row(page, "Text Color")
	row.locator(".lucide-plus-circle").first.click()
	page.wait_for_selector(DROPDOWN)
	settle(page, 600)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 30, box["y"] - 60, 360, 240), SECTION, "properties-panel-2")
	page.keyboard.press("Escape")


@shot(SECTION, "properties-panel-3")
def property_search(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	page.locator(RIGHT_PANEL).get_by_placeholder("Search properties").fill("border")
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, height=230), SECTION, "properties-panel-3")
	page.locator(RIGHT_PANEL).get_by_placeholder("Search properties").fill("")


# Layout and spacing


@shot(SECTION, "layout-and-spacing-1")
def stack_layout(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_container(page, "Browse the collection", named(blocks, "Hero Actions")["blockId"])
	save(panel_crop(page, "Layout", 330), SECTION, "layout-and-spacing-1")


@shot(SECTION, "layout-and-spacing-2")
def grid_layout(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_container(page, "Potted & ready", named(blocks, "Features Grid")["blockId"])
	save(panel_crop(page, "Layout", 300), SECTION, "layout-and-spacing-2")


@shot(SECTION, "layout-and-spacing-3")
def spacing_section(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_container(page, "Potted & ready", named(blocks, "Feature · Potted & ready")["blockId"])
	scroll_panel_to(page, "Spacing")
	page.locator(RIGHT_PANEL).get_by_text("Set separately").first.click()
	settle(page, 500)
	save(panel_crop(page, "Spacing", 230), SECTION, "layout-and-spacing-3")


# Typography


@shot(SECTION, "typography-1")
def typography_section(page):
	open_editor(page)
	select_block(page, "Bring something")
	save(panel_crop(page, "Typography", 330), SECTION, "typography-1")


@shot(SECTION, "typography-2")
def font_picker(page):
	open_editor(page)
	select_block(page, "Bring something")
	scroll_panel_to(page, "Typography")
	row = property_row(page, "Family")
	row.locator("input").first.click()
	settle(page, 1500)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 30, box["y"] - 20, 360, 380), SECTION, "typography-2")
	page.keyboard.press("Escape")


# Backgrounds, borders and shadows


@shot(SECTION, "backgrounds-borders-shadows-1")
def style_section(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_container(page, "Potted & ready", named(blocks, "Feature · Potted & ready")["blockId"])
	save(panel_crop(page, "Style", 420), SECTION, "backgrounds-borders-shadows-1")


@shot(SECTION, "backgrounds-borders-shadows-2")
def background_popover(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_container(page, "Potted & ready", named(blocks, "Feature · Potted & ready")["blockId"])
	scroll_panel_to(page, "Style")
	page.locator(RIGHT_PANEL).get_by_label("Open background picker").first.click()
	page.wait_for_selector(".background-popover-body")
	settle(page, 800)
	popover = page.locator(".background-popover-body").bounding_box()
	row = property_row(page, "Background").bounding_box()
	x = popover["x"] - 10
	save(clip_around(page, x, popover["y"] - 10, row["x"] + row["width"] - x + 10, popover["height"] + 20), SECTION, "backgrounds-borders-shadows-2")
	page.keyboard.press("Escape")


@shot(SECTION, "backgrounds-borders-shadows-3")
def shadow_popover(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_container(page, "Potted & ready", named(blocks, "Feature · Potted & ready")["blockId"])
	scroll_panel_to(page, "Style")
	row = property_row(page, "Shadow")
	row.locator("div.absolute.left-2").first.click()
	page.wait_for_selector(".shadow-popover-body")
	settle(page, 800)
	popover = page.locator(".shadow-popover-body").bounding_box()
	box = row.bounding_box()
	x = popover["x"] - 10
	save(clip_around(page, x, popover["y"] - 10, box["x"] + box["width"] - x + 10, popover["height"] + 20), SECTION, "backgrounds-borders-shadows-3")
	page.keyboard.press("Escape")


# Size and position


@shot(SECTION, "size-and-position-1")
def dimension_section(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_block(page, "Bring something")
	select_layer(page, named(blocks, "Hero Image")["blockId"])
	save(panel_crop(page, "Dimension", 250), SECTION, "size-and-position-1")


@shot(SECTION, "size-and-position-2")
def sticky_position(page):
	blocks = home_blocks(page)
	navbar = named(blocks, "Navbar")
	navbar["baseStyles"] = {**navbar.get("baseStyles", {}), "position": "sticky", "top": "0px", "zIndex": "10"}
	name = scratch_page(page, "Sticky", blocks)
	open_page(page, name)
	open_tab(page, 1)
	select_layer(page, navbar["blockId"])
	save(panel_crop(page, "Position", 250), SECTION, "size-and-position-2")


# Hover, focus and transitions


@shot(SECTION, "states-and-transitions-1")
def hover_row(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	save(panel_crop(page, "Style", 150), SECTION, "states-and-transitions-1")


@shot(SECTION, "states-and-transitions-2")
def state_dropdown(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	scroll_panel_to(page, "Style")
	row = property_row(page, "Background")
	row.locator(".lucide-plus-circle").first.click()
	page.wait_for_selector(DROPDOWN)
	settle(page, 600)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 30, box["y"] - 20, 360, 220), SECTION, "states-and-transitions-2")
	page.keyboard.press("Escape")


@shot(SECTION, "states-and-transitions-3")
def transition_section(page):
	blocks = home_blocks(page)
	button = named(blocks, "Primary Button")
	button["baseStyles"] = {
		**button.get("baseStyles", {}),
		"transitionDuration": "300ms",
		"transitionTimingFunction": "ease-out",
		"transitionProperty": "all",
	}
	name = scratch_page(page, "Transition", blocks)
	open_page(page, name)
	select_block(page, "Browse the collection")
	scroll_panel_to(page, "Transition")
	page.locator(RIGHT_PANEL).get_by_text("Transition", exact=True).first.click()
	settle(page, 600)
	save(panel_crop(page, "Transition", 300), SECTION, "states-and-transitions-3")


# Responsive design


@shot(SECTION, "responsive-1")
def tablet_view(page):
	open_editor(page)
	page.locator(BREAKPOINT_BAR).locator("span").nth(2).click()
	settle(page, 2000)
	save(grab(page), SECTION, "responsive-1")


@shot(SECTION, "responsive-2")
def breakpoint_bar(page):
	open_editor(page)
	page.locator(BREAKPOINT_BAR).locator("span").nth(2).click()
	settle(page, 1500)
	bar = page.locator(BREAKPOINT_BAR).bounding_box()
	save(clip_around(page, bar["x"] - 420, bar["y"] - 24, bar["width"] + 460, 140), SECTION, "responsive-2")


@shot(SECTION, "responsive-3")
def mobile_override(page):
	open_editor(page)
	show_only_breakpoint(page, -1)
	select_block(page, "Bring something")
	save(panel_crop(page, "Typography", 330), SECTION, "responsive-3")


# Light and dark mode


@shot(SECTION, "dark-mode-1")
def canvas_dark(page):
	open_editor(page)
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 2000)
	save(grab(page), SECTION, "dark-mode-1")
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 500)


@shot(SECTION, "dark-mode-2")
def dark_mode_setting(page):
	open_editor(page)
	open_settings_group(page, "General", 1)
	save(setting_crop(page, "Disable Auto Dark Mode"), SECTION, "dark-mode-2")
	page.keyboard.press("Escape")


# Design tokens


@shot(SECTION, "design-tokens-1")
def token_manager(page):
	open_editor(page)
	page.keyboard.press("Control+Shift+v")
	page.wait_for_selector(TOKEN_POPUP)
	settle(page, 1500)
	save(grab(page, TOKEN_POPUP, padding=8), SECTION, "design-tokens-1")


@shot(SECTION, "design-tokens-2")
def token_picker(page):
	open_editor(page)
	select_block(page, "Bring something")
	scroll_panel_to(page, "Style")
	row = property_row(page, "Text Color")
	row.locator("input").first.click()
	settle(page, 1200)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 30, box["y"] - 20, 360, 360), SECTION, "design-tokens-2")
	page.keyboard.press("Escape")


@shot(SECTION, "design-tokens-3")
def new_token_dialog(page):
	blocks = home_blocks(page)
	title = named(blocks, "Hero Title")
	title["baseStyles"] = {**title.get("baseStyles", {}), "color": "#B5533C"}
	name = scratch_page(page, "Tokens", blocks)
	open_page(page, name)
	select_block(page, "Bring something")
	scroll_panel_to(page, "Style")
	row = property_row(page, "Text Color")
	row.locator("input").first.click()
	settle(page, 1000)
	page.get_by_text("Save as Token", exact=True).first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 800)
	page.locator(DIALOG).locator("input").first.fill("terracotta")
	settle(page, 300)
	save(grab(page, DIALOG), SECTION, "design-tokens-3")
	page.keyboard.press("Escape")


# Images, video and assets


@shot(SECTION, "assets-1")
def image_options(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_block(page, "Bring something")
	select_layer(page, named(blocks, "Hero Image")["blockId"])
	save(panel_crop(page, "Image Options", 190), SECTION, "assets-1")


@shot(SECTION, "assets-2")
def image_popover(page):
	open_editor(page)
	blocks = home_blocks(page)
	select_block(page, "Bring something")
	select_layer(page, named(blocks, "Hero Image")["blockId"])
	scroll_panel_to(page, "Image Options")
	row = property_row(page, "Image URL")
	row.locator("img").first.click()
	settle(page, 1200)
	popover = page.locator(".w-64.rounded-lg.bg-surface-base").last.bounding_box()
	box = row.bounding_box()
	x = popover["x"] - 10
	save(clip_around(page, x, popover["y"] - 10, box["x"] + box["width"] - x + 10, popover["height"] + 20), SECTION, "assets-2")
	page.keyboard.press("Escape")


@shot(SECTION, "assets-3")
def webp_setting(page):
	open_editor(page)
	open_settings_group(page, "General", 1)
	save(setting_crop(page, "Auto convert images to WebP"), SECTION, "assets-3")
	page.keyboard.press("Escape")


# Custom CSS and attributes


@shot(SECTION, "custom-css-1")
def more_styles(page):
	blocks = home_blocks(page)
	image = named(blocks, "Hero Image")
	image["baseStyles"] = {**image.get("baseStyles", {}), "aspectRatio": "4 / 5", "mixBlendMode": "multiply"}
	name = scratch_page(page, "More styles", blocks)
	open_page(page, name)
	select_block(page, "Bring something")
	select_layer(page, image["blockId"])
	save(panel_crop(page, "More Styles", 190), SECTION, "custom-css-1")


@shot(SECTION, "custom-css-2")
def attributes(page):
	blocks = home_blocks(page)
	button = named(blocks, "Primary Button")
	button["classes"] = ["cta", "cta-primary"]
	button["customAttributes"] = {"data-analytics": "hero-cta"}
	name = scratch_page(page, "Attributes", blocks)
	open_page(page, name)
	select_block(page, "Browse the collection")
	scroll_panel_to(page, "Options")
	page.locator(RIGHT_PANEL).get_by_text("Accessibility", exact=True).first.click()
	settle(page, 600)
	save(panel_crop(page, "Options", 520), SECTION, "custom-css-2")


@shot(SECTION, "cleanup")
def cleanup(page):
	"""Delete the scratch pages and folder. Run last."""
	pages = api(page, "get", "Builder Page", params={"filters": json.dumps({"project_folder": FOLDER})})
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	for doc in folders:
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
