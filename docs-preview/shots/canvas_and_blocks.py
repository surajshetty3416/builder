"""Canvas and blocks screenshots. One @shot per frame, named <slug>-<n>.

Selections use the Fronds Home page read-only. Frames that change state use
scratch pages in the folder "Docs canvas-and-blocks"; `cleanup` deletes them.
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
	grab,
	open_editor,
	page_name,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "canvas-and-blocks"
FOLDER = "Docs canvas-and-blocks"
CANVAS = "[data-builder-canvas]"
MENU = "[role='menu']"
DESKTOP = ".canvas[data-breakpoint='desktop']"


def csrf_headers(page):
	"""Frappe rejects a POST without the token once the session has one; the editor page exposes it."""
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=Home")
	return {"X-Frappe-CSRF-Token": page.evaluate("window.csrf_token || ''")}


def api(page, method, path, **kwargs):
	if method != "get":
		kwargs["headers"] = csrf_headers(page)
	response = getattr(page.request, method)(f"{SITE}/api/resource/{path}", **kwargs)
	assert response.ok, f"{path}: {response.status} {response.text()[:200]}"
	return response.json().get("data")


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def scratch_page(page, title, blocks):
	"""Create (or reuse) a scratch page titled `Docs canvas-and-blocks <title>`."""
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


def open_scratch(page, name):
	page.goto(f"{SITE}/builder/page/{name}")
	page.wait_for_selector(".canvas [data-block-id]")
	settle(page, 2000)


def block_el(page, block_id):
	return page.locator(f"{DESKTOP} [data-block-id='{block_id}']").first


def center(box):
	return box["x"] + box["width"] / 2, box["y"] + box["height"] / 2


def clip_around(page, x, y, width, height):
	clip = {
		"x": max(min(x, VIEWPORT["width"] - width), 0),
		"y": max(min(y, VIEWPORT["height"] - height), 0),
		"width": width,
		"height": height,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=clip)))


def pan_to(page, target):
	"""The canvas is transformed, not scrolled, so wheel over it until the block is in view."""
	canvas = page.locator(CANVAS).bounding_box()
	page.mouse.move(canvas["x"] + canvas["width"] / 2, canvas["y"] + canvas["height"] / 2)
	for _ in range(20):
		box = target.bounding_box()
		if box and canvas["y"] + 120 < box["y"] < canvas["y"] + canvas["height"] - 200:
			break
		page.mouse.wheel(0, 300 if box["y"] > canvas["y"] else -300)
		page.wait_for_timeout(250)
	settle(page, 600)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def unscroll_layers(page):
	"""Selecting a block scrolls the tree sideways to the row; show it from its left edge."""
	page.locator(LEFT_PANEL).evaluate("el => el.querySelectorAll('*').forEach(n => { if (n.scrollLeft) n.scrollLeft = 0 })")
	settle(page, 400)


# Working on the canvas


@shot(SECTION, "canvas-1")
def selection_handles(page):
	open_editor(page)
	page.locator(f"{DESKTOP} img").first.click(force=True)
	settle(page, 800)
	save(grab(page), SECTION, "canvas-1")


@shot(SECTION, "canvas-2")
def marquee(page):
	open_editor(page)
	blocks = home_blocks(page)
	title = block_el(page, find_blocks(blocks, lambda b: b.get("blockName") == "Section Title")[0]["blockId"])
	pan_to(page, title)
	cards = find_blocks(blocks, lambda b: str(b.get("blockName", "")).startswith("Feature · "))
	last_card = block_el(page, cards[2]["blockId"]).bounding_box()
	box = title.bounding_box()
	canvas = page.locator(CANVAS).bounding_box()
	start_x, start_y = canvas["x"] + 40, box["y"] - 30
	page.mouse.move(start_x, start_y)
	page.mouse.down()
	page.mouse.move(start_x + 100, start_y + 100, steps=5)
	page.mouse.move(last_card["x"] + last_card["width"] + 30, last_card["y"] + last_card["height"] + 30, steps=12)
	page.wait_for_timeout(400)
	save(grab(page, CANVAS), SECTION, "canvas-2")
	page.mouse.up()
	settle(page, 500)


@shot(SECTION, "canvas-3")
def desktop_and_mobile(page):
	open_editor(page)
	page.locator(BREAKPOINT_BAR).locator("span").last.click()
	settle(page, 2000)
	save(grab(page), SECTION, "canvas-3")


@shot(SECTION, "canvas-4")
def canvas_dark_mode(page):
	open_editor(page)
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 2000)
	save(grab(page, CANVAS), SECTION, "canvas-4")
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 500)


# Adding blocks


@shot(SECTION, "adding-blocks-1")
def insert_tab(page):
	open_editor(page)
	open_tab(page, 0)
	save(grab(page, LEFT_PANEL, height=640), SECTION, "adding-blocks-1")


@shot(SECTION, "adding-blocks-2")
def drawing_tools(page):
	open_editor(page)
	page.keyboard.press("c")
	settle(page, 500)
	save(grab(page, f"{TOOLBAR} .left-3", padding=12), SECTION, "adding-blocks-2")
	page.keyboard.press("v")


@shot(SECTION, "adding-blocks-3")
def drawn_container(page):
	name = scratch_page(page, "Draw", [])
	open_scratch(page, name)
	root = page.locator(f"{DESKTOP} [data-block-id='root']").bounding_box()
	page.keyboard.press("c")
	settle(page, 300)
	x, y = root["x"] + root["width"] * 0.2, root["y"] + 60
	page.mouse.move(x, y)
	page.mouse.down()
	page.mouse.move(x + root["width"] * 0.6, y + 140, steps=12)
	page.mouse.up()
	settle(page, 800)
	page.mouse.click(x + root["width"] * 0.3, y + 70)
	settle(page, 800)
	save(grab(page), SECTION, "adding-blocks-3")


@shot(SECTION, "adding-blocks-4")
def search_blocks(page):
	open_editor(page)
	page.keyboard.press("Control+Shift+f")
	page.wait_for_selector("input[placeholder='Search blocks...']")
	page.locator("input[placeholder='Search blocks...']").fill("plant")
	settle(page, 1000)
	popup = "div.shadow-2xl:has(input[placeholder='Search blocks...'])"
	save(grab(page, popup, padding=8), SECTION, "adding-blocks-4")


# Arranging and nesting blocks


@shot(SECTION, "arranging-blocks-1")
def drop_indicator(page):
	name = scratch_page(page, "Home copy", home_blocks(page))
	open_scratch(page, name)
	cards = find_blocks(home_blocks(page), lambda b: str(b.get("blockName", "")).startswith("Feature · "))
	first, second, third = (block_el(page, card["blockId"]) for card in cards[:3])
	third.scroll_into_view_if_needed()
	settle(page, 800)
	a, b, c = first.bounding_box(), second.bounding_box(), third.bounding_box()
	x, y = center(c)
	page.mouse.move(x, y)
	page.mouse.down()
	page.mouse.move(x + 12, y + 12, steps=4)
	gap_x = (a["x"] + a["width"] + b["x"]) / 2
	page.mouse.move(gap_x, y, steps=15)
	page.wait_for_timeout(400)
	save(grab(page, CANVAS), SECTION, "arranging-blocks-1")
	page.keyboard.press("Escape")
	page.mouse.up()
	settle(page, 500)


@shot(SECTION, "arranging-blocks-2")
def context_menu(page):
	open_editor(page)
	card = find_blocks(home_blocks(page), lambda b: b.get("blockName") == "Feature · Potted & ready")[0]
	el = block_el(page, card["blockId"])
	el.scroll_into_view_if_needed()
	settle(page, 600)
	box = el.bounding_box()
	x, y = box["x"] + box["width"] - 5, box["y"] + box["height"] - 5
	page.mouse.click(x, y, button="right")
	page.wait_for_selector(MENU)
	settle(page, 600)
	save(clip_around(page, box["x"] - 40, box["y"] - 60, 560, 480), SECTION, "arranging-blocks-2")
	page.keyboard.press("Escape")


@shot(SECTION, "arranging-blocks-3")
def grid_layout(page):
	open_editor(page)
	grid = find_blocks(home_blocks(page), lambda b: b.get("blockName") == "Features Grid")[0]
	select_block(page, "Potted & ready")
	page.locator(f"[data-block-layer-id='{grid['blockId']}'] .layer-label").first.click()
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, from_text="Layout", height=300), SECTION, "arranging-blocks-3")


# The Layers panel


@shot(SECTION, "layers-1")
def layers_tree(page):
	open_editor(page)
	select_block(page, "Potted & ready")
	open_tab(page, 1)
	unscroll_layers(page)
	save(grab(page, LEFT_PANEL, height=640), SECTION, "layers-1")


@shot(SECTION, "layers-2")
def layers_context_menu(page):
	open_editor(page)
	select_block(page, "Potted & ready")
	open_tab(page, 1)
	card = find_blocks(home_blocks(page), lambda b: b.get("blockName") == "Feature · Potted & ready")[0]
	unscroll_layers(page)
	layer = page.locator(f"[data-block-layer-id='{card['blockId']}'] .layer-label").first
	layer.click(button="right")
	page.wait_for_selector(MENU)
	settle(page, 600)
	box = layer.bounding_box()
	save(clip_around(page, box["x"] - 120, box["y"] - 40, 520, 440), SECTION, "layers-2")
	page.keyboard.press("Escape")


# Block templates


@shot(SECTION, "block-templates-1")
def structure_templates(page):
	open_editor(page)
	open_tab(page, 0)
	panel = page.locator(LEFT_PANEL)
	panel.get_by_text("Structure", exact=True).first.evaluate("el => el.scrollIntoView({block: 'start'})")
	panel.evaluate("el => el.querySelectorAll('*').forEach(n => { if (n.scrollTop) n.scrollTop -= 64 })")
	settle(page, 600)
	save(grab(page, LEFT_PANEL, from_text="Structure", height=560), SECTION, "block-templates-1")


@shot(SECTION, "block-templates-2")
def template_dropped(page):
	name = scratch_page(page, "Home copy", home_blocks(page))
	open_scratch(page, name)
	open_tab(page, 0)
	card = page.locator(LEFT_PANEL).get_by_text("Hero 1", exact=True).first.locator("xpath=..")
	features = find_blocks(home_blocks(page), lambda b: b.get("blockName") == "Section · Features")[0]
	target = block_el(page, features["blockId"])
	box = target.bounding_box()
	card.drag_to(target, target_position={"x": box["width"] / 2, "y": 8})
	settle(page, 1500)
	save(grab(page), SECTION, "block-templates-2")


@shot(SECTION, "block-templates-3")
def save_block_template_dialog(page):
	open_editor(page)
	card = page.locator(f"{DESKTOP} [data-block-id]", has_text="Potted & ready").first
	card.scroll_into_view_if_needed()
	settle(page, 600)
	x, y = center(card.bounding_box())
	page.mouse.click(x, y, button="right")
	page.wait_for_selector(MENU)
	page.locator(MENU).get_by_text("Save as Block Template", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 800)
	page.locator(DIALOG).locator("input").first.fill("Feature card")
	settle(page, 300)
	save(grab(page, DIALOG), SECTION, "block-templates-3")
	page.keyboard.press("Escape")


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
