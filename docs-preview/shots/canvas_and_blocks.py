"""Canvas and blocks screenshots. One @shot per frame, named <slug>-<n>.

Selections use the Bureau home page read-only. Frames that change state use
copies of it in the folder "Docs reshoot canvas-and-blocks"; `canvas-and-blocks-cleanup` deletes
them. Bureau has no dark-mode token values, so the dark-mode frame uses Denim.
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
	settle,
	shot,
)

SECTION = "canvas-and-blocks"
FOLDER = "Docs reshoot canvas-and-blocks"
GROUP = "Bureau"
HOME = "BUREAU® · Brands impossible to ignore"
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


def home_copy(page, title):
	"""Create a fresh copy of Bureau Home titled `Docs reshoot canvas-and-blocks <title>`."""
	ensure_folder(page)
	full_title = f"{FOLDER} {title}"
	existing = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": full_title})})
	for doc in existing:
		api(page, "delete", f"Builder Page/{doc['name']}")
	doc = api(
		page,
		"post",
		"Builder Page",
		data={"page_title": full_title, "project_folder": FOLDER, "blocks": json.dumps(home_blocks(page))},
	)
	return doc["name"]


def home_blocks(page):
	doc = api(page, "get", f"Builder Page/{page_name(page, HOME, GROUP)}")
	return json.loads(doc.get("draft_blocks") or doc["blocks"])


def block_id(page, name):
	"""Bureau's block names are cut at a fixed length, so match them by prefix."""
	return find_blocks(home_blocks(page), lambda b: str(b.get("blockName", "")).startswith(name))[0]["blockId"]


def find_blocks(blocks, predicate, found=None):
	found = [] if found is None else found
	for block in blocks:
		if predicate(block):
			found.append(block)
		find_blocks(block.get("children", []), predicate, found)
	return found


def open_home(page):
	open_editor(page, HOME, folder=GROUP)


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


def click_block(page, block_id, button="left"):
	"""Click just inside the block's top-left corner, where no child sits in Bureau's covers."""
	box = block_el(page, block_id).bounding_box()
	page.mouse.click(box["x"] + 8, box["y"] + 8, button=button)
	settle(page, 800)
	return box


def park_pointer(page):
	"""Move the pointer onto the gray canvas so no hover outline lands in the frame."""
	canvas = page.locator(CANVAS).bounding_box()
	page.mouse.move(canvas["x"] + 30, canvas["y"] + canvas["height"] - 30)
	settle(page, 400)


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
	open_home(page)
	click_block(page, block_id(page, "Cover Face · Volt"))
	unscroll_layers(page)
	park_pointer(page)
	save(grab(page), SECTION, "canvas-1")


@shot(SECTION, "canvas-2")
def marquee(page):
	open_home(page)
	heading = block_el(page, block_id(page, "Work Heading")).bounding_box()
	row = block_el(page, block_id(page, "Work Row 2")).bounding_box()
	canvas = page.locator(CANVAS).bounding_box()
	start_x, start_y = canvas["x"] + 40, heading["y"] - 12
	page.mouse.move(start_x, start_y)
	page.mouse.down()
	page.mouse.move(start_x + 100, start_y + 100, steps=5)
	page.mouse.move(row["x"] + row["width"] + 30, row["y"] + row["height"] + 16, steps=12)
	page.wait_for_timeout(400)
	save(grab(page, CANVAS), SECTION, "canvas-2")
	page.mouse.up()
	settle(page, 500)


@shot(SECTION, "canvas-3")
def desktop_and_mobile(page):
	open_home(page)
	page.locator(BREAKPOINT_BAR).locator("span").last.click()
	park_pointer(page)
	settle(page, 2000)
	save(grab(page), SECTION, "canvas-3")


@shot(SECTION, "canvas-4")
def canvas_dark_mode(page):
	open_editor(page, "DENIM® · Loud jeans for quiet people", folder="Denim")
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 2000)
	save(grab(page, CANVAS), SECTION, "canvas-4")
	page.locator(BREAKPOINT_BAR).locator("span").first.click()
	settle(page, 500)


# Adding blocks


@shot(SECTION, "adding-blocks-1")
def insert_tab(page):
	open_home(page)
	open_tab(page, 0)
	save(grab(page, LEFT_PANEL, height=640), SECTION, "adding-blocks-1")


@shot(SECTION, "adding-blocks-2")
def drawing_tools(page):
	open_home(page)
	page.keyboard.press("c")
	settle(page, 500)
	save(grab(page, f"{TOOLBAR} .left-3", padding=12), SECTION, "adding-blocks-2")
	page.keyboard.press("v")


@shot(SECTION, "adding-blocks-3")
def drawn_container(page):
	open_scratch(page, home_copy(page, "Draw"))
	hero = block_el(page, block_id(page, "Hero Headline")).bounding_box()
	page.keyboard.press("c")
	settle(page, 300)
	x, y = hero["x"] + hero["width"] + 30, hero["y"] + 10
	page.mouse.move(x, y)
	page.mouse.down()
	page.mouse.move(x + 80, y + 70, steps=12)
	page.mouse.up()
	settle(page, 1200)
	save(grab(page), SECTION, "adding-blocks-3")


@shot(SECTION, "adding-blocks-4")
def search_blocks(page):
	open_home(page)
	page.keyboard.press("Control+Shift+f")
	page.wait_for_selector("input[placeholder='Search blocks...']")
	page.locator("input[placeholder='Search blocks...']").fill("brand")
	settle(page, 1000)
	popup = "div.shadow-2xl:has(input[placeholder='Search blocks...'])"
	save(grab(page, popup, padding=8), SECTION, "adding-blocks-4")


# Arranging and nesting blocks


@shot(SECTION, "arranging-blocks-1")
def drop_indicator(page):
	open_scratch(page, home_copy(page, "Drag"))
	bloom = block_id(page, "Cover · Bloom")
	select_layer(page, bloom)
	volt, mellow = (block_el(page, block_id(page, name)).bounding_box() for name in ("Cover · Volt", "Cover · Mellow"))
	x, y = center(block_el(page, bloom).bounding_box())
	page.mouse.move(x, y)
	page.mouse.down()
	page.mouse.move(x + 12, y + 12, steps=4)
	gap_x = (volt["x"] + volt["width"] + mellow["x"]) / 2
	page.mouse.move(gap_x, volt["y"] + volt["height"] / 2, steps=15)
	page.wait_for_timeout(400)
	save(grab(page, CANVAS), SECTION, "arranging-blocks-1")
	page.keyboard.press("Escape")
	page.mouse.up()
	settle(page, 500)


@shot(SECTION, "arranging-blocks-2")
def context_menu(page):
	open_home(page)
	box = click_block(page, block_id(page, "Cover Face · Volt"), button="right")
	page.wait_for_selector(MENU)
	settle(page, 600)
	save(clip_around(page, box["x"] - 40, box["y"] - 60, 560, 480), SECTION, "arranging-blocks-2")
	page.keyboard.press("Escape")


@shot(SECTION, "arranging-blocks-3")
def grid_layout(page):
	open_scratch(page, home_copy(page, "Grid"))
	select_layer(page, block_id(page, "Work Row 1"))
	panel = page.locator(RIGHT_PANEL)
	panel.get_by_text("Grid", exact=True).first.click()
	settle(page, 1000)
	save(grab(page, RIGHT_PANEL, from_text="Layout", height=300), SECTION, "arranging-blocks-3")


def select_layer(page, block_id):
	"""Containers covered by their children are picked from the Layers tab; select a child first to expand the tree."""
	click_block(page, find_child_id(page, block_id))
	open_tab(page, 1)
	unscroll_layers(page)
	page.locator(f"[data-block-layer-id='{block_id}'] .layer-label").first.click()
	settle(page, 800)


def find_child_id(page, parent_id):
	parent = find_blocks(home_blocks(page), lambda b: b.get("blockId") == parent_id)[0]
	return parent["children"][0]["children"][0]["blockId"]


# The Layers panel


@shot(SECTION, "layers-1")
def layers_tree(page):
	open_home(page)
	block_el(page, block_id(page, "Svc Title · 01")).click(force=True)
	settle(page, 800)
	open_tab(page, 1)
	unscroll_layers(page)
	save(grab(page, LEFT_PANEL, height=640), SECTION, "layers-1")


@shot(SECTION, "layers-2")
def layers_context_menu(page):
	open_home(page)
	block_el(page, block_id(page, "Svc Title · 01")).click(force=True)
	settle(page, 800)
	open_tab(page, 1)
	unscroll_layers(page)
	layer = page.locator(f"[data-block-layer-id='{block_id(page, 'Service Rows')}'] .layer-label").first
	box = layer.bounding_box()
	layer.click(button="right", position={"x": box["width"] - 4, "y": box["height"] / 2})
	page.wait_for_selector(MENU)
	settle(page, 600)
	save(clip_around(page, box["x"] - 120, box["y"] - 40, 520, 440), SECTION, "layers-2")
	page.keyboard.press("Escape")


# Block templates


@shot(SECTION, "block-templates-1")
def structure_templates(page):
	open_home(page)
	open_tab(page, 0)
	panel = page.locator(LEFT_PANEL)
	panel.get_by_text("Structure", exact=True).first.evaluate("el => el.scrollIntoView({block: 'start'})")
	panel.evaluate("el => el.querySelectorAll('*').forEach(n => { if (n.scrollTop) n.scrollTop -= 64 })")
	settle(page, 600)
	save(grab(page, LEFT_PANEL, from_text="Structure", height=560), SECTION, "block-templates-1")


@shot(SECTION, "block-templates-2")
def template_dropped(page):
	open_scratch(page, home_copy(page, "Templates"))
	open_tab(page, 0)
	card = page.locator(LEFT_PANEL).get_by_text("Hero 1", exact=True).first.locator("xpath=..")
	root = block_el(page, "root")
	page_box = root.bounding_box()
	work = block_el(page, block_id(page, "Section · Work")).bounding_box()
	# the root's side padding is the only spot between two sections that belongs to the root itself
	x, y = (work["x"] - page_box["x"]) / 2, work["y"] - page_box["y"] + 2
	card.drag_to(root, target_position={"x": x, "y": y})
	settle(page, 1500)
	save(grab(page), SECTION, "block-templates-2")


@shot(SECTION, "block-templates-3")
def save_block_template_dialog(page):
	open_home(page)
	click_block(page, block_id(page, "Cover Face · Volt"), button="right")
	page.wait_for_selector(MENU)
	page.locator(MENU).get_by_text("Save as Block Template", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 800)
	page.locator(DIALOG).locator("input").first.fill("Work cover")
	settle(page, 300)
	save(grab(page, DIALOG), SECTION, "block-templates-3")
	page.keyboard.press("Escape")


@shot(SECTION, "canvas-and-blocks-cleanup")
def cleanup(page):
	"""Delete the scratch pages and folder. Run last."""
	# a /api/resource GET filtered on project_folder returns nothing on this site; the list method filters reliably
	response = page.request.post(
		f"{SITE}/api/method/frappe.client.get_list",
		data={"doctype": "Builder Page", "filters": json.dumps({"project_folder": FOLDER})},
		headers=csrf_headers(page),
	)
	pages = response.json()["message"]
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	for doc in folders:
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
