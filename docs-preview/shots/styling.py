"""Styling screenshots. One @shot per frame, named <slug>-<n>.

Frames are shot on the Lull template group, except Hover, focus and transitions,
which use Denim. Selections open the group's pages read-only. Frames that change
a style copy a group page into the folder "Docs reshoot styling"; run the
"styling-cleanup" shot last to remove them.
"""

import copy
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
	grab,
	save,
	select_block,
	settle,
	shot,
	show_only_breakpoint,
)

SECTION = "styling"
FOLDER = "Docs reshoot styling"
LULL = "Lull"
DENIM = "Denim"
LULL_HOME = "Lull - A slow studio"
LULL_CLASSES = "Classes"
DENIM_HOME = "DENIM® · Loud jeans for quiet people"
HEADLINE = "Move gently."
BUTTON = "Book a class"
DENIM_BUTTON = "SHOP ALL"
TOKEN_POPUP = "#popovers div.shadow-2xl:has-text('Design Tokens')"
DROPDOWN = "[role='menu']"


def csrf_token(page):
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=All Pages")
	return page.evaluate("window.csrf_token")


def call(page, endpoint, **kwargs):
	headers = {"X-Frappe-CSRF-Token": csrf_token(page)}
	response = page.request.post(f"{SITE}/api/method/{endpoint}", data=kwargs, headers=headers)
	body = response.json()
	if not response.ok:
		raise RuntimeError(body.get("exception") or body)
	return body.get("message")


def names(page, doctype, **filters):
	rows = call(page, "frappe.client.get_list", doctype=doctype, filters=filters, limit_page_length=100)
	return [row["name"] for row in rows]


def group_page(page, folder, title):
	return names(page, "Builder Page", project_folder=folder, page_title=title)[0]


def page_blocks(page, name):
	doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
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


def block_id(page, folder, title, name):
	return named(page_blocks(page, group_page(page, folder, title)), name)["blockId"]


def scratch_page(page, title, folder, source, edit):
	"""Copy a group page's blocks into `Docs reshoot styling <title>` after `edit(blocks)`; reused if it exists."""
	full_title = f"{FOLDER} {title}"
	found = names(page, "Builder Page", page_title=full_title)
	if found:
		return found[0]
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "frappe.client.insert", doc={"doctype": "Builder Project Folder", "folder_name": FOLDER})
	blocks = copy.deepcopy(page_blocks(page, group_page(page, folder, source)))
	edit(blocks)
	doc = {
		"doctype": "Builder Page",
		"page_title": full_title,
		"project_folder": FOLDER,
		"blocks": json.dumps(blocks),
		"draft_blocks": json.dumps(blocks),
	}
	return call(page, "frappe.client.insert", doc=doc)["name"]


def open_page(page, name):
	page.goto(f"{SITE}/builder/page/{name}")
	page.wait_for_selector(".canvas [data-block-id]")
	settle(page, 2000)


def open_group_page(page, folder, title):
	open_page(page, group_page(page, folder, title))


def open_lull(page, title=LULL_HOME):
	open_group_page(page, LULL, title)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def select_layer(page, layer_id):
	"""Select a container through the Layers tab; the tree only lists a block once its parent is open."""
	page.locator(f"[data-block-layer-id='{layer_id}'] .layer-label").first.click()
	settle(page, 800)


def select_container(page, text_inside, layer_id):
	"""Select a text block inside the container so its layer row exists, then click that row."""
	select_block(page, text_inside)
	select_layer(page, layer_id)


def select_on_canvas(page, canvas_id):
	page.locator(f".canvas [data-block-id='{canvas_id}']").first.click(force=True)
	settle(page, 800)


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


def set_styles(blocks, name, **styles):
	block = named(blocks, name)
	block["baseStyles"] = {**block.get("baseStyles", {}), **styles}
	return block


def plans_edit(blocks):
	set_styles(blocks, "Plans Row", display="grid", gridTemplateColumns="repeat(3, 1fr)")
	line = "var(--22bb33cc-0004-4b04-8b04-bbcc0004aa04, #E8DCD2)"
	set_styles(blocks, "Plan · Drop in", borderColor=line, borderStyle="solid", borderWidth="1px")


def open_plans(page):
	name = scratch_page(page, "Plans", LULL, LULL_CLASSES, plans_edit)
	open_page(page, name)
	return named(page_blocks(page, name), "Plan · Drop in")["blockId"]


def arch_image_id(page):
	return block_id(page, LULL, LULL_HOME, "Arch Photo · Image")


# How the properties panel works


@shot(SECTION, "properties-panel-1")
def panel_overview(page):
	open_lull(page)
	select_block(page, BUTTON)
	save(grab(page, RIGHT_PANEL, height=720), SECTION, "properties-panel-1")


@shot(SECTION, "properties-panel-2")
def label_dropdown(page):
	open_lull(page)
	select_block(page, BUTTON)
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
	open_lull(page)
	select_block(page, BUTTON)
	page.locator(RIGHT_PANEL).get_by_placeholder("Search properties").fill("border")
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, height=230), SECTION, "properties-panel-3")
	page.locator(RIGHT_PANEL).get_by_placeholder("Search properties").fill("")


# Layout and spacing


@shot(SECTION, "layout-and-spacing-1")
def stack_layout(page):
	actions = block_id(page, LULL, LULL_HOME, "Hero CTAs")
	open_lull(page)
	select_container(page, BUTTON, actions)
	save(panel_crop(page, "Layout", 330), SECTION, "layout-and-spacing-1")


@shot(SECTION, "layout-and-spacing-2")
def grid_layout(page):
	name = scratch_page(page, "Plans", LULL, LULL_CLASSES, plans_edit)
	open_page(page, name)
	select_container(page, "Drop in", named(page_blocks(page, name), "Plans Row")["blockId"])
	save(panel_crop(page, "Layout", 300), SECTION, "layout-and-spacing-2")


@shot(SECTION, "layout-and-spacing-3")
def spacing_section(page):
	card = block_id(page, LULL, LULL_CLASSES, "Plan · Drop in")
	open_lull(page, LULL_CLASSES)
	select_container(page, "Drop in", card)
	save(panel_crop(page, "Spacing", 230), SECTION, "layout-and-spacing-3")


# Typography


@shot(SECTION, "typography-1")
def typography_section(page):
	open_lull(page)
	select_block(page, HEADLINE)
	save(panel_crop(page, "Typography", 330), SECTION, "typography-1")


@shot(SECTION, "typography-2")
def font_picker(page):
	open_lull(page)
	select_block(page, HEADLINE)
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
	select_container(page, "Drop in", open_plans(page))
	save(panel_crop(page, "Style", 420), SECTION, "backgrounds-borders-shadows-1")


@shot(SECTION, "backgrounds-borders-shadows-2")
def background_popover(page):
	select_container(page, "Drop in", open_plans(page))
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
	select_container(page, "Drop in", open_plans(page))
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
	image = arch_image_id(page)
	open_lull(page)
	select_on_canvas(page, image)
	save(panel_crop(page, "Dimension", 250), SECTION, "size-and-position-1")


@shot(SECTION, "size-and-position-2")
def sticky_position(page):
	def edit(blocks):
		set_styles(blocks, "Navbar", position="sticky", top="0px", zIndex="10")

	name = scratch_page(page, "Sticky", LULL, LULL_HOME, edit)
	open_page(page, name)
	open_tab(page, 1)
	select_layer(page, named(page_blocks(page, name), "Navbar")["blockId"])
	save(panel_crop(page, "Position", 250), SECTION, "size-and-position-2")


# Hover, focus and transitions


@shot(SECTION, "states-and-transitions-1")
def hover_row(page):
	open_group_page(page, DENIM, DENIM_HOME)
	select_block(page, DENIM_BUTTON)
	save(panel_crop(page, "Style", 230), SECTION, "states-and-transitions-1")


@shot(SECTION, "states-and-transitions-2")
def state_dropdown(page):
	# every Denim button already has a hover fill, which hides On Hover from this menu; the price tag has none
	price = block_id(page, DENIM, DENIM_HOME, "Tile Price · Baggy 04")
	open_group_page(page, DENIM, DENIM_HOME)
	select_on_canvas(page, price)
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
	def edit(blocks):
		button = set_styles(
			blocks, "Board Link", transitionDuration="300ms", transitionTimingFunction="ease-out", transitionProperty="all"
		)
		button["baseStyles"].pop("transition", None)

	name = scratch_page(page, "Transition", DENIM, DENIM_HOME, edit)
	open_page(page, name)
	select_block(page, DENIM_BUTTON)
	scroll_panel_to(page, "Transition")
	page.locator(RIGHT_PANEL).get_by_text("Transition", exact=True).first.click()
	settle(page, 600)
	save(panel_crop(page, "Transition", 300), SECTION, "states-and-transitions-3")


# Responsive design


@shot(SECTION, "responsive-1")
def tablet_view(page):
	open_lull(page)
	page.locator(BREAKPOINT_BAR).locator("span").nth(2).click()
	settle(page, 2000)
	save(grab(page), SECTION, "responsive-1")


@shot(SECTION, "responsive-2")
def breakpoint_bar(page):
	open_lull(page)
	page.locator(BREAKPOINT_BAR).locator("span").nth(2).click()
	settle(page, 1500)
	bar = page.locator(BREAKPOINT_BAR).bounding_box()
	save(clip_around(page, bar["x"] - 420, bar["y"] - 24, bar["width"] + 460, 140), SECTION, "responsive-2")


@shot(SECTION, "responsive-3")
def mobile_override(page):
	open_lull(page)
	show_only_breakpoint(page, -1)
	select_block(page, HEADLINE)
	save(panel_crop(page, "Typography", 330), SECTION, "responsive-3")


# Light and dark mode


@shot(SECTION, "dark-mode-1")
def canvas_dark(page):
	open_lull(page)
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 2000)
	save(grab(page), SECTION, "dark-mode-1")
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 500)


@shot(SECTION, "dark-mode-2")
def dark_mode_setting(page):
	open_lull(page)
	open_settings_group(page, "General", 1)
	save(setting_crop(page, "Disable Auto Dark Mode"), SECTION, "dark-mode-2")
	page.keyboard.press("Escape")


# Design tokens


@shot(SECTION, "design-tokens-1")
def token_manager(page):
	open_lull(page)
	page.keyboard.press("Control+Shift+v")
	page.wait_for_selector(TOKEN_POPUP)
	settle(page, 1500)
	# the site holds every template group's palette; the search matches group names too
	page.locator(TOKEN_POPUP).get_by_placeholder("Search tokens").fill("lull")
	settle(page, 800)
	save(grab(page, TOKEN_POPUP, padding=8), SECTION, "design-tokens-1")


@shot(SECTION, "design-tokens-2")
def token_picker(page):
	# typing into a color field could store a value, so this runs on a copy
	name = scratch_page(page, "Token picker", LULL, LULL_HOME, lambda blocks: None)
	open_page(page, name)
	select_block(page, HEADLINE)
	scroll_panel_to(page, "Style")
	row = property_row(page, "Text Color")
	row.locator("input").first.click()
	settle(page, 600)
	# the field's list cannot be narrowed to a token group, and every other Lull name repeats in other groups
	page.keyboard.type("sa")
	settle(page, 1200)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 30, box["y"] - 20, 360, 180), SECTION, "design-tokens-2")
	page.keyboard.press("Escape")


@shot(SECTION, "design-tokens-3")
def new_token_dialog(page):
	def edit(blocks):
		set_styles(blocks, "Hero Line 1", color="#A0674B")

	name = scratch_page(page, "Tokens", LULL, LULL_HOME, edit)
	open_page(page, name)
	select_block(page, HEADLINE)
	scroll_panel_to(page, "Style")
	row = property_row(page, "Text Color")
	row.locator("input").first.click()
	settle(page, 1000)
	page.get_by_text("Save as Token", exact=True).first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 800)
	page.locator(DIALOG).locator("input").first.fill("clay")
	settle(page, 300)
	save(grab(page, DIALOG), SECTION, "design-tokens-3")
	page.keyboard.press("Escape")


# Images, video and assets


@shot(SECTION, "assets-1")
def image_options(page):
	image = arch_image_id(page)
	open_lull(page)
	select_on_canvas(page, image)
	save(panel_crop(page, "Image Options", 190), SECTION, "assets-1")


@shot(SECTION, "assets-2")
def image_popover(page):
	image = arch_image_id(page)
	open_lull(page)
	select_on_canvas(page, image)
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
	open_lull(page)
	open_settings_group(page, "General", 1)
	save(setting_crop(page, "Auto convert images to WebP"), SECTION, "assets-3")
	page.keyboard.press("Escape")


# Custom CSS and attributes


@shot(SECTION, "custom-css-1")
def more_styles(page):
	def edit(blocks):
		arch = set_styles(blocks, "Arch Photo", mixBlendMode="multiply", overflowX="hidden", overflowY="hidden")
		arch["baseStyles"].pop("overflow")

	name = scratch_page(page, "More styles", LULL, LULL_HOME, edit)
	open_page(page, name)
	select_container(page, HEADLINE, named(page_blocks(page, name), "Arch Photo")["blockId"])
	save(panel_crop(page, "More Styles", 190), SECTION, "custom-css-1")


@shot(SECTION, "custom-css-2")
def attributes(page):
	def edit(blocks):
		button = named(blocks, "Pill · Book a class")
		button["classes"] = ["cta", "cta-primary"]
		button["customAttributes"] = {"data-analytics": "hero-cta"}

	name = scratch_page(page, "Attributes", LULL, LULL_HOME, edit)
	open_page(page, name)
	select_block(page, BUTTON)
	scroll_panel_to(page, "Options")
	page.locator(RIGHT_PANEL).get_by_text("Accessibility", exact=True).first.click()
	settle(page, 600)
	save(panel_crop(page, "Options", 520), SECTION, "custom-css-2")


@shot(SECTION, "styling-cleanup")
def cleanup(page):
	"""Delete the scratch pages, any client scripts they carry, and the folder. Run last."""
	for name in names(page, "Builder Page", project_folder=FOLDER):
		doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
		call(page, "frappe.client.delete", doctype="Builder Page", name=name)
		for row in doc.get("client_scripts", []):
			call(page, "frappe.client.delete", doctype="Builder Client Script", name=row["builder_script"])
	for name in names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "frappe.client.delete", doctype="Builder Project Folder", name=name)
	print("scratch state removed")
