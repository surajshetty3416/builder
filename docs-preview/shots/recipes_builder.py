"""Site-builder recipe screenshots. One @shot per frame, named <slug>-<n>.

Reference frames open a template group's home page read-only (Aurora, Field,
Ridge, and Bureau for the concepts page). Frames that need state use scratch
pages in the folder "Docs recipes", one scratch User Font and two scratch
tokens; `cleanup` deletes them and clears the home page setting it set.
"""

import base64
import io
import json
from pathlib import Path

from PIL import Image

from capture import (
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	VIEWPORT,
	api,
	csrf_headers,
	grab,
	open_dashboard,
	open_editor,
	page_name,
	save,
	select_block,
	settle,
	shot,
	show_only_breakpoint,
)

SECTION = "recipes"
FOLDER = "Docs recipes"
DESKTOP = ".canvas[data-breakpoint='desktop']"
TOKEN_POPUP = "#popovers div.shadow-2xl:has-text('Design Tokens')"
TEMPLATES = Path(__file__).resolve().parents[2] / "builder" / "builder" / "builder_block_template"
FONT_NAME = "Docs Mono"
FONT_FILE = Path("/tmp/DocsMono.ttf")
ACCENT = {"token_name": "docs-accent", "type": "Color", "value": "#3b5bdb", "dark_value": "#91a7ff"}
DISPLAY = {"token_name": "docs-display", "type": "Font", "value": FONT_NAME}
HOMES = {
	"Aurora": "Aurora · Your team's work, in perfect sync",
	"Field": "Field Journal - Issue 07",
	"Ridge": "RIDGE · Photographs from the north",
	"Bureau": "BUREAU® · Brands impossible to ignore",
}
SVG = (
	'<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 24 24" fill="none" '
	'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
	'<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>'
)


# Scratch state


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def scratch_page(page, title, blocks):
	"""Create a scratch page titled `Docs recipes <title>`, replacing an older copy so the blocks are current."""
	ensure_folder(page)
	full_title = f"{FOLDER} {title}"
	for doc in api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": full_title})}):
		api(page, "delete", f"Builder Page/{doc['name']}")
	doc = api(
		page,
		"post",
		"Builder Page",
		data={"page_title": full_title, "project_folder": FOLDER, "blocks": json.dumps(blocks)},
	)
	return doc["name"]


def ensure_token(page, token):
	found = api(page, "get", "Builder Token", params={"filters": json.dumps({"token_name": token["token_name"]})})
	if found:
		return found[0]["name"]
	return api(page, "post", "Builder Token", data=token)["name"]


def token_var(page, token):
	"""The form the editor writes: the token id with its light value as fallback."""
	return f"var(--{ensure_token(page, token)}, {token['value']})"


def ensure_font(page):
	if api(page, "get", "User Font", params={"filters": json.dumps({"font_name": FONT_NAME})}):
		return
	response = page.request.post(
		f"{SITE}/api/method/upload_file",
		multipart={
			"file": {"name": FONT_FILE.name, "mimeType": "font/ttf", "buffer": FONT_FILE.read_bytes()},
			"is_private": "0",
		},
		headers=csrf_headers(page),
	)
	assert response.ok, response.text()[:200]
	file_url = response.json()["message"]["file_url"]
	api(page, "post", "User Font", data={"font_name": FONT_NAME, "font_file": file_url})


def set_home_page(page, route):
	api(page, "put", "Builder Settings/Builder Settings", data={"home_page": route})


def home_page_setting(page):
	return api(page, "get", "Builder Settings/Builder Settings").get("home_page") or ""


# Blocks


def block(element, block_id, styles=None, children=None, name=None, **extra):
	return {
		"element": element,
		"blockId": block_id,
		"blockName": name or block_id,
		"attributes": {},
		"classes": [],
		"baseStyles": {"display": "flex", "flexDirection": "column", "flexShrink": 0, **(styles or {})},
		"mobileStyles": {},
		"tabletStyles": {},
		"children": children or [],
		**extra,
	}


def text(block_id, html, element="p", styles=None):
	return {
		"element": element,
		"blockId": block_id,
		"blockName": block_id,
		"attributes": {},
		"classes": [],
		"baseStyles": {"fontSize": "16px", "lineHeight": "1.5", **(styles or {})},
		"mobileStyles": {},
		"tabletStyles": {},
		"innerHTML": html,
	}


def image(block_id, src, alt, styles=None):
	doc = block("img", block_id, styles)
	doc["attributes"] = {"src": src, "alt": alt}
	doc["baseStyles"] = {"objectFit": "cover", **(styles or {})}
	return doc


def root(children):
	"""A page's blocks are a list with the root first."""
	return [{
		"element": "div",
		"originalElement": "body",
		"blockId": "root",
		"blockName": "Root",
		"attributes": {},
		"classes": [],
		"baseStyles": {"display": "flex", "flexWrap": "wrap", "flexShrink": 0, "flexDirection": "column", "alignItems": "center"},
		"mobileStyles": {},
		"tabletStyles": {},
		"children": children,
	}]


def template_block(name):
	return json.loads(json.loads((TEMPLATES / name / f"{name}.json").read_text())["block"])


def find_blocks(blocks, predicate, found=None):
	found = [] if found is None else found
	for item in blocks:
		if predicate(item):
			found.append(item)
		find_blocks(item.get("children", []), predicate, found)
	return found


def named(blocks, name):
	return find_blocks(blocks, lambda b: b.get("blockName") == name)[0]


def group_blocks(page, group):
	doc = api(page, "get", f"Builder Page/{page_name(page, HOMES[group], group)}")
	return json.loads(doc.get("draft_blocks") or doc["blocks"])


def ridge_photos(page):
	"""The Unsplash pictures Ridge already shows; the scratch grid reuses them rather than inventing URLs."""
	images = find_blocks(group_blocks(page, "Ridge"), lambda b: b.get("element") == "img")
	return [(b["attributes"]["src"], b["attributes"].get("alt", "")) for b in images]


def feature_card(index, title, body):
	return block(
		"div",
		f"docs-feature-{index}",
		{"gap": "8px", "padding": "24px", "width": "30%", "border": "1px solid #e5e7eb", "borderRadius": "12px"},
		[
			text(f"docs-feature-{index}-title", title, "h3", {"fontSize": "20px", "fontWeight": "600"}),
			text(f"docs-feature-{index}-body", body, "p", {"color": "#525252"}),
		],
		name=f"Feature {index}",
	)


def landing_blocks(page):
	features = block(
		"div",
		"docs-features",
		{"flexDirection": "row", "gap": "24px", "padding": "64px 40px", "width": "100%", "justifyContent": "center"},
		[
			feature_card(1, "Fast setup", "Start from a blank page and have a hero in a minute."),
			feature_card(2, "One source of truth", "Tokens hold the colors, so a retheme is one edit."),
			feature_card(3, "Responsive by default", "Rows become columns on mobile with one override."),
		],
		name="Features",
	)
	button = block(
		"a",
		"docs-cta-button",
		{"flexDirection": "row", "padding": "12px 24px", "backgroundColor": "#ffffff", "borderRadius": "8px"},
		[text("docs-cta-button-text", "Start free", "p", {"color": "#111111", "fontWeight": "500"})],
		name="CTA Button",
	)
	button["attributes"] = {"href": "#"}
	cta = block(
		"div",
		"docs-cta",
		{"alignItems": "center", "gap": "16px", "padding": "80px 40px", "width": "100%", "backgroundColor": token_var(page, ACCENT)},
		[
			text("docs-cta-title", "Ready to try it?", "h2", {"fontSize": "32px", "fontWeight": "600", "color": "#ffffff", "textAlign": "center"}),
			text("docs-cta-sub", "Free for small teams, no card needed.", "p", {"color": "#ffffff"}),
			button,
		],
		name="CTA",
	)
	return root([template_block("hero_1"), features, template_block("testimonial_1"), cta])


def split_blocks(page):
	src, alt = ridge_photos(page)[0]
	column = block(
		"div",
		"docs-split-text",
		{"gap": "16px", "width": "50%", "justifyContent": "center"},
		[
			text("docs-split-title", "Walks worth the early start", "h2", {"fontSize": "36px", "fontWeight": "600", "lineHeight": "1.2"}),
			text("docs-split-body", "Three weeks on foot, one valley at a time. The photographs came back with more than the notebook did.", "p", {"color": "#525252"}),
		],
		name="Text",
	)
	column["mobileStyles"] = {"width": "100%"}
	picture = image("docs-split-image", src, alt, {"width": "50%", "height": "380px", "borderRadius": "12px"})
	picture["mobileStyles"] = {"width": "100%", "height": "260px"}
	section = block(
		"div",
		"docs-split",
		{"flexDirection": "row", "gap": "48px", "padding": "64px 40px", "width": "100%", "alignItems": "center"},
		[column, picture],
		name="Split",
	)
	section["mobileStyles"] = {"flexDirection": "column"}
	return root([section])


def grid_blocks(page):
	cells = [
		image(f"docs-grid-{index}", src, alt, {"width": "100%", "height": "240px", "borderRadius": "8px"})
		for index, (src, alt) in enumerate(ridge_photos(page)[:6], 1)
	]
	grid = block(
		"div",
		"docs-grid",
		{"display": "grid", "gridTemplateColumns": "repeat(3, minmax(0, 1fr))", "gap": "16px", "padding": "64px 40px", "width": "100%"},
		cells,
		name="Grid",
	)
	grid["tabletStyles"] = {"gridTemplateColumns": "repeat(2, minmax(0, 1fr))"}
	grid["mobileStyles"] = {"gridTemplateColumns": "repeat(1, minmax(0, 1fr))"}
	return root([grid])


def font_blocks():
	return root(
		[
			block(
				"div",
				"docs-font-section",
				{"gap": "16px", "padding": "64px 40px", "width": "100%"},
				[
					text("docs-font-heading", "Set in Docs Mono", "h1", {"fontSize": "40px", "fontFamily": FONT_NAME}),
					text("docs-font-body", "Body text stays in the default family.", "p", {"color": "#525252"}),
				],
				name="Font section",
			)
		]
	)


def paste_blocks():
	return root(
		[
			block(
				"div",
				"docs-paste",
				{"gap": "24px", "padding": "64px 40px", "width": "100%"},
				[text("docs-paste-label", "Pasted blocks land inside the selected container.")],
				name="Paste target",
			)
		]
	)


# Editor helpers


def open_page(page, name):
	page.goto(f"{SITE}/builder/page/{name}")
	page.wait_for_selector(".canvas [data-block-id]")
	settle(page, 2000)


def group_home(page, group):
	open_editor(page, HOMES[group], folder=group)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def select_layer(page, block_id):
	"""Select a container through the Layers tab; the tree only lists a block once its parent is open."""
	page.locator(f"[data-block-layer-id='{block_id}'] .layer-label").first.click()
	settle(page, 800)


def click_block(page, block_id, canvas=DESKTOP):
	page.locator(f"{canvas} [data-block-id='{block_id}']").first.click(force=True)
	page.wait_for_timeout(500)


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


def pan_to(page, target):
	"""The canvas is transformed, not scrolled, so wheel over it until the block is in view."""
	canvas = page.locator("[data-builder-canvas]").bounding_box()
	page.mouse.move(canvas["x"] + canvas["width"] / 2, canvas["y"] + canvas["height"] / 2)
	for _ in range(20):
		box = target.bounding_box()
		if box and canvas["y"] + 120 < box["y"] < canvas["y"] + canvas["height"] - 200:
			break
		page.mouse.wheel(0, 300 if box["y"] > canvas["y"] else -300)
		page.wait_for_timeout(250)
	settle(page, 600)


def open_token_manager(page, tab=None, search=None):
	page.keyboard.press("Control+Shift+v")
	page.wait_for_selector(TOKEN_POPUP)
	settle(page, 1200)
	popup = page.locator(TOKEN_POPUP)
	if tab:
		# the tab label carries a count, "Fonts · 1"
		popup.locator("button", has_text=tab).first.click()
		settle(page, 800)
	if search:
		popup.get_by_placeholder("Search tokens").fill(search)
		settle(page, 800)
	return popup


def synthetic_paste(page, svg=None, png=None):
	"""Fire the paste event the editor listens for, with the clipboard payload a reader would have."""
	page.evaluate(
		"""({svg, png}) => {
			const data = new DataTransfer();
			if (svg) data.setData("text/plain", svg);
			if (png) {
				const bytes = Uint8Array.from(atob(png), (c) => c.charCodeAt(0));
				data.items.add(new File([bytes], "pasted.png", { type: "image/png" }));
			}
			document.body.dispatchEvent(new ClipboardEvent("paste", { clipboardData: data, bubbles: true, cancelable: true }));
		}""",
		{"svg": svg, "png": png},
	)
	settle(page, 2500)


def png_base64():
	picture = Image.new("RGB", (480, 300), "#3b5bdb")
	for y in range(300):
		for x in range(480):
			picture.putpixel((x, y), (59 + x // 6, 91 + y // 4, 219 - x // 12))
	buffer = io.BytesIO()
	picture.save(buffer, "PNG")
	return base64.b64encode(buffer.getvalue()).decode()


# How Builder thinks


@shot("getting-started", "concepts-1")
def layers_beside_canvas(page):
	group_home(page, "Bureau")
	blocks = group_blocks(page, "Bureau")
	hero = [b for b in blocks[0]["children"] if "Hero" in (b.get("blockName") or "")]
	section = hero[0] if hero else blocks[0]["children"][1]
	open_tab(page, 1)
	select_layer(page, section["blockId"])
	save(grab(page), "getting-started", "concepts-1")


# Build a landing page from scratch


@shot(SECTION, "landing-page-1")
def aurora_reference(page):
	group_home(page, "Aurora")
	save(grab(page), SECTION, "landing-page-1")


@shot(SECTION, "landing-page-2")
def hero_dropped(page):
	name = scratch_page(page, "Landing start", root([]))
	open_page(page, name)
	open_tab(page, 0)
	card = page.locator(LEFT_PANEL).get_by_text("Hero 1", exact=True).first.locator("xpath=..")
	target = page.locator(f"{DESKTOP} [data-block-id='root']").first
	card.drag_to(target)
	settle(page, 2000)
	save(grab(page), SECTION, "landing-page-2")


@shot(SECTION, "landing-page-3")
def feature_row(page):
	name = scratch_page(page, "Landing", landing_blocks(page))
	open_page(page, name)
	select_block(page, "Fast setup")
	select_layer(page, "docs-features")
	scroll_panel_to(page, "Layout")
	save(grab(page), SECTION, "landing-page-3")


@shot(SECTION, "landing-page-5")
def cta_with_token(page):
	name = page_name(page, f"{FOLDER} Landing", FOLDER)
	open_page(page, name)
	select_block(page, "Ready to try it?")
	select_layer(page, "docs-cta")
	pan_to(page, page.locator(f"{DESKTOP} [data-block-id='docs-cta']").first)
	scroll_panel_to(page, "Style")
	save(grab(page), SECTION, "landing-page-5")


@shot(SECTION, "landing-page-4")
def token_manager(page):
	name = page_name(page, f"{FOLDER} Landing", FOLDER)
	open_page(page, name)
	open_token_manager(page, search="docs")
	save(grab(page, TOKEN_POPUP), SECTION, "landing-page-4")
	page.keyboard.press("Escape")


@shot(SECTION, "landing-page-6")
def homepage_setting(page):
	name = page_name(page, f"{FOLDER} Landing", FOLDER)
	route = api(page, "get", f"Builder Page/{name}")["route"]
	previous = home_page_setting(page)
	set_home_page(page, f"/{route}")
	try:
		open_dashboard(page)
		page.get_by_text("Settings", exact=True).first.click()
		page.wait_for_selector(DIALOG)
		settle(page, 1500)
		save(grab(page, DIALOG, height=600), SECTION, "landing-page-6")
	finally:
		set_home_page(page, previous)


# Two-column section


@shot(SECTION, "two-column-section-1")
def field_reference(page):
	group_home(page, "Field")
	section = named(group_blocks(page, "Field"), "Section · Front Page")
	select_block(page, "The cover story")
	select_layer(page, section["blockId"])
	scroll_panel_to(page, "Layout")
	save(grab(page), SECTION, "two-column-section-1")


@shot(SECTION, "two-column-section-2")
def split_desktop(page):
	name = scratch_page(page, "Two column", split_blocks(page))
	open_page(page, name)
	select_block(page, "Walks worth")
	select_layer(page, "docs-split")
	scroll_panel_to(page, "Layout")
	save(grab(page), SECTION, "two-column-section-2")


@shot(SECTION, "two-column-section-3")
def split_mobile(page):
	name = page_name(page, f"{FOLDER} Two column", FOLDER)
	open_page(page, name)
	show_only_breakpoint(page, -1)
	select_block(page, "Walks worth")
	select_layer(page, "docs-split")
	scroll_panel_to(page, "Layout")
	save(grab(page), SECTION, "two-column-section-3")


# Image grid


@shot(SECTION, "image-grid-1")
def ridge_reference(page):
	group_home(page, "Ridge")
	section = named(group_blocks(page, "Ridge"), "Section · Mosaic")
	select_block(page, "Landscapes")
	select_layer(page, section["blockId"])
	pan_to(page, page.locator(f"{DESKTOP} [data-block-id='{section['blockId']}']").first)
	save(grab(page), SECTION, "image-grid-1")


@shot(SECTION, "image-grid-2")
def grid_desktop(page):
	name = scratch_page(page, "Image grid", grid_blocks(page))
	open_page(page, name)
	click_block(page, "docs-grid-1")
	select_layer(page, "docs-grid")
	scroll_panel_to(page, "Layout")
	save(grab(page), SECTION, "image-grid-2")


@shot(SECTION, "image-grid-3")
def grid_image_fit(page):
	name = page_name(page, f"{FOLDER} Image grid", FOLDER)
	open_page(page, name)
	click_block(page, "docs-grid-1")
	scroll_panel_to(page, "Image Options")
	row = property_row(page, "Image URL")
	row.locator("img").first.click()
	settle(page, 1200)
	popover = page.locator(".w-64.rounded-lg.bg-surface-base").last.bounding_box()
	box = row.bounding_box()
	x = popover["x"] - 10
	save(clip_around(page, x, popover["y"] - 10, box["x"] + box["width"] - x + 10, popover["height"] + 20), SECTION, "image-grid-3")
	page.keyboard.press("Escape")


@shot(SECTION, "image-grid-4")
def grid_mobile(page):
	name = page_name(page, f"{FOLDER} Image grid", FOLDER)
	open_page(page, name)
	show_only_breakpoint(page, -1)
	click_block(page, "docs-grid-1", canvas=".canvas[data-breakpoint='mobile']")
	select_layer(page, "docs-grid")
	scroll_panel_to(page, "Layout")
	save(grab(page), SECTION, "image-grid-4")


# Custom font


@shot(SECTION, "custom-font-1")
def family_list(page):
	ensure_font(page)
	name = scratch_page(page, "Font", font_blocks())
	open_page(page, name)
	select_block(page, "Set in Docs Mono")
	scroll_panel_to(page, "Typography")
	row = property_row(page, "Family")
	row.locator("input").first.click()
	settle(page, 1500)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 30, box["y"] - 20, 360, 380), SECTION, "custom-font-1")
	page.keyboard.press("Escape")


@shot(SECTION, "custom-font-2")
def font_token(page):
	ensure_font(page)
	ensure_token(page, DISPLAY)
	name = page_name(page, f"{FOLDER} Font", FOLDER)
	open_page(page, name)
	open_token_manager(page, tab="Fonts", search="docs")
	save(grab(page, TOKEN_POPUP), SECTION, "custom-font-2")
	page.keyboard.press("Escape")


# Paste from the clipboard


@shot(SECTION, "paste-from-clipboard-1")
def pasted_svg(page):
	name = scratch_page(page, "Paste", paste_blocks())
	open_page(page, name)
	select_block(page, "Pasted blocks land")
	select_layer(page, "docs-paste")
	synthetic_paste(page, svg=SVG)
	page.locator(f"{DESKTOP} [data-block-id]:has(svg)").last.click(force=True)
	settle(page, 1000)
	scroll_panel_to(page, "HTML Options")
	save(grab(page), SECTION, "paste-from-clipboard-1")


@shot(SECTION, "paste-from-clipboard-2")
def pasted_image(page):
	name = page_name(page, f"{FOLDER} Paste", FOLDER)
	open_page(page, name)
	select_block(page, "Pasted blocks land")
	select_layer(page, "docs-paste")
	synthetic_paste(page, png=png_base64())
	page.wait_for_selector(f"{DESKTOP} img[src*='/files/']")
	settle(page, 1500)
	page.locator(f"{DESKTOP} [data-block-id]:has(> img[src*='/files/'])").last.click(force=True)
	settle(page, 1000)
	scroll_panel_to(page, "Image Options")
	save(grab(page), SECTION, "paste-from-clipboard-2")


@shot(SECTION, "recipes-builder-cleanup")
def cleanup(page):
	"""Delete the scratch pages, folder, font and tokens, and clear a home page still pointing at them. Run last."""
	# a /api/resource GET filtered on project_folder returns nothing on this site; the list method filters reliably
	pages = page.request.post(
		f"{SITE}/api/method/frappe.client.get_list",
		headers=csrf_headers(page),
		data={"doctype": "Builder Page", "fields": json.dumps(["name", "route"]), "filters": json.dumps({"project_folder": FOLDER})},
	).json()["message"]
	if any(home_page_setting(page) == f"/{doc['route']}" for doc in pages if doc.get("route")):
		set_home_page(page, "")
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	for doc in api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})}):
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	for token in (ACCENT, DISPLAY):
		for doc in api(page, "get", "Builder Token", params={"filters": json.dumps({"token_name": token["token_name"]})}):
			api(page, "delete", f"Builder Token/{doc['name']}")
	for doc in api(page, "get", "User Font", params={"filters": json.dumps({"font_name": FONT_NAME})}):
		api(page, "delete", f"User Font/{doc['name']}")
	for doc in api(page, "get", "File", params={"filters": json.dumps({"file_name": FONT_FILE.name})}):
		api(page, "delete", f"File/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
