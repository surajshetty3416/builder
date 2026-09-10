"""Components screenshots. One @shot per frame, named <slug>-<n>.

The Fronds components on Home are used read-only. Everything else lives in the
folder "Docs components": a page with a plain card to save as a component, two
scratch components (a card with props, a script and CSS; a country list with a
data script and a collection) listed only on the second scratch page, which
holds pinned instances of both. The card component is changed once after the
instances are pinned so the page shows the update badge. Run
"components-cleanup" last to remove the pages, the folder and both components.
"""

import io
import json
import time
import uuid

from PIL import Image

from capture import (
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	VIEWPORT,
	api,
	grab,
	open_editor,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "components"
FOLDER = "Docs components"
CARD_PAGE = f"{FOLDER} Card page"
INSTANCES_PAGE = f"{FOLDER} Instances"
CARD_ID = "docs_components_card"
CARD_NAME = f"{FOLDER} Card"
LIST_ID = "docs_components_country_list"
LIST_NAME = f"{FOLDER} Country list"
MENU = "[role='menu']"
VISIBLE_CANVAS = ".canvas-container:visible .canvas"

FONT = "Inter"

CARD_JS = """const price = this.querySelector(".card-price");
price.textContent = "$" + Math.round(Number(props.price)) + " / month";
"""

CARD_CSS = """.card-button {
  transition: opacity 150ms ease;
}
.card-button:hover {
  opacity: 0.85;
}
"""

LIST_SCRIPT = """limit = int(props.limit or 4)
rows = frappe.db.get_all(
    "Country",
    fields=["name", "code"],
    order_by="name asc",
    limit_page_length=limit,
)
component.rows = rows
component.summary = str(len(rows)) + " countries"
component.component_data = {"count": len(rows)}
"""


def block_id():
	return uuid.uuid4().hex[:8]


def prop(label, type, default, **options):
	return {
		"label": label,
		"isStandard": True,
		"isDynamic": False,
		"isPassedDown": True,
		"comesFrom": None,
		"value": None,
		"propOptions": {
			"type": type,
			"isRequired": False,
			"options": {"defaultValue": default, **options},
			"dependencies": {},
		},
	}


def from_props(key, property="innerHTML", type="key"):
	return {"key": key, "type": type, "property": property, "comesFrom": "props"}


def from_component(key, property="innerHTML", type="key"):
	return {"key": key, "type": type, "property": property, "comesFrom": "componentData"}


def text(element, html, name, data_key=None, **styles):
	block = {"element": element, "blockId": block_id(), "blockName": name, "innerHTML": html, "baseStyles": styles}
	if data_key:
		block["dataKey"] = data_key
	return block


def container(name, children, styles=None, **extra):
	block = {
		"element": "div",
		"blockId": block_id(),
		"blockName": name,
		"baseStyles": {"display": "flex", "flexDirection": "column", **(styles or {})},
		"children": children,
	}
	block.update(extra)
	return block


def root(children):
	styles = {
		"display": "flex",
		"flexDirection": "column",
		"alignItems": "center",
		"paddingTop": "64px",
		"paddingBottom": "64px",
		"gap": "32px",
		"fontFamily": FONT,
	}
	return {"element": "div", "originalElement": "body", "blockId": "root", "baseStyles": styles, "children": children}


CARD_STYLES = {
	"gap": "12px",
	"padding": "24px",
	"width": "280px",
	"borderWidth": "1px",
	"borderStyle": "solid",
	"borderColor": "#e5e7eb",
	"borderRadius": "12px",
	"backgroundColor": "#ffffff",
}
BUTTON_STYLES = {
	"display": "flex",
	"justifyContent": "center",
	"padding": "10px 16px",
	"borderRadius": "8px",
	"backgroundColor": "#2563eb",
	"color": "#ffffff",
	"fontSize": "14px",
	"fontWeight": "600",
	"textDecoration": "none",
}


def plain_card():
	"""The block the reader saves as a component: no props, no script."""
	return container(
		"Pricing card",
		[
			text("h3", "Starter", "Title", fontSize="22px", fontWeight="600"),
			text("p", "For small teams", "Tagline", fontSize="14px", color="#6b7280"),
			text("p", "$19 / month", "Price", fontSize="28px", fontWeight="700"),
			{
				"element": "a",
				"blockId": block_id(),
				"blockName": "Button",
				"innerHTML": "Choose plan",
				"attributes": {"href": "#"},
				"baseStyles": BUTTON_STYLES,
			},
		],
		CARD_STYLES,
	)


def card_definition():
	return {
		"element": "div",
		"blockId": "card_root",
		"blockName": "Pricing card",
		"classes": ["docs-card"],
		"baseStyles": {"display": "flex", "flexDirection": "column", "fontFamily": FONT, **CARD_STYLES},
		"props": {
			"title": prop("Title", "string", "Starter"),
			"price": prop("Price per month", "number", 19),
			"featured": prop("Featured", "boolean", "false", trueLabel="Yes", falseLabel="No"),
			"accent": prop("Accent color", "color", "#2563eb"),
		},
		"clientScript": {"js": CARD_JS, "css": CARD_CSS},
		"children": [
			{
				"element": "span",
				"blockId": "card_badge",
				"blockName": "Badge",
				"innerHTML": "Most popular",
				"visibilityCondition": {"key": "featured", "comesFrom": "props"},
				"baseStyles": {
					"fontSize": "12px",
					"fontWeight": "600",
					"color": "#065f46",
					"backgroundColor": "#d1fae5",
					"padding": "2px 8px",
					"borderRadius": "999px",
					"width": "fit-content",
				},
			},
			{
				"element": "h3",
				"blockId": "card_title",
				"blockName": "Title",
				"innerHTML": "Starter",
				"dataKey": from_props("title"),
				"baseStyles": {"fontSize": "22px", "fontWeight": "600"},
			},
			{
				"element": "p",
				"blockId": "card_price",
				"blockName": "Price",
				"classes": ["card-price"],
				"innerHTML": "$19 / month",
				"baseStyles": {"fontSize": "28px", "fontWeight": "700"},
			},
			{
				"element": "a",
				"blockId": "card_button",
				"blockName": "Button",
				"classes": ["card-button"],
				"innerHTML": "Choose plan",
				"attributes": {"href": "#"},
				"dynamicValues": [from_props("accent", "backgroundColor", "style")],
				"baseStyles": BUTTON_STYLES,
			},
		],
	}


def list_definition():
	row = {
		"element": "div",
		"blockId": "list_row",
		"blockName": "Row",
		"baseStyles": {
			"display": "flex",
			"flexDirection": "row",
			"justifyContent": "space-between",
			"padding": "10px 14px",
			"borderWidth": "1px",
			"borderStyle": "solid",
			"borderColor": "#e5e7eb",
			"borderRadius": "8px",
		},
		"children": [
			{
				"element": "p",
				"blockId": "list_name",
				"blockName": "Name",
				"innerHTML": "Country",
				"dataKey": from_component("name"),
				"baseStyles": {"fontSize": "15px", "fontWeight": "500"},
			},
			{
				"element": "p",
				"blockId": "list_code",
				"blockName": "Code",
				"innerHTML": "xx",
				"dataKey": from_component("code"),
				"baseStyles": {"fontSize": "13px", "color": "#6b7280"},
			},
		],
	}
	return {
		"element": "div",
		"blockId": "list_root",
		"blockName": "Country list",
		"baseStyles": {"display": "flex", "flexDirection": "column", "gap": "12px", "width": "480px", "fontFamily": FONT},
		"props": {
			"heading": prop("Heading", "string", "Countries"),
			"limit": prop("Rows", "number", 4),
		},
		"children": [
			{
				"element": "h3",
				"blockId": "list_heading",
				"blockName": "Heading",
				"innerHTML": "Countries",
				"dataKey": from_props("heading"),
				"baseStyles": {"fontSize": "22px", "fontWeight": "600"},
			},
			{
				"element": "p",
				"blockId": "list_summary",
				"blockName": "Summary",
				"innerHTML": "0 countries",
				"dataKey": from_component("summary"),
				"baseStyles": {"fontSize": "14px", "color": "#6b7280"},
			},
			{
				"element": "div",
				"blockId": "list_rows",
				"blockName": "Rows",
				"isRepeaterBlock": True,
				"dataKey": {"key": "rows", "comesFrom": "componentData"},
				"baseStyles": {"display": "flex", "flexDirection": "column", "gap": "8px"},
				"children": [row],
			},
		],
	}


def skeleton(children, owner):
	"""Instance children mirror the definition by referenceBlockId; a collection keeps its flag."""
	out = []
	for child in children or []:
		ref = {"blockId": block_id(), "referenceBlockId": child["blockId"], "isChildOfComponent": owner}
		if child.get("isRepeaterBlock"):
			ref["isRepeaterBlock"] = True
		ref["children"] = skeleton(child.get("children"), owner)
		out.append(ref)
	return out


def instance(definition, component_id, version, values=None):
	props = {}
	for name, value in (values or {}).items():
		declaration = json.loads(json.dumps(definition["props"][name]))
		declaration["value"] = value
		props[name] = declaration
	return {
		"blockId": block_id(),
		"extendedFromComponent": component_id,
		"componentVersion": version,
		"props": props,
		"baseStyles": {},
		"children": skeleton(definition["children"], component_id),
	}


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def scratch_page(page, title, route, blocks):
	ensure_folder(page)
	existing = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": title})})
	if existing:
		return existing[0]["name"]
	doc = {
		"page_title": title,
		"project_folder": FOLDER,
		"route": route,
		"blocks": json.dumps(blocks),
		"draft_blocks": json.dumps(blocks),
	}
	return api(page, "post", "Builder Page", data=doc)["name"]


def latest_version(page, component_id):
	rows = api(
		page,
		"get",
		"Builder Snapshot",
		params={
			"filters": json.dumps(
				{
					"reference_doctype": "Builder Component",
					"reference_name": component_id,
					"snapshot_type": "Component Version",
				}
			),
			"fields": json.dumps(["name"]),
			"order_by": "creation desc",
			"limit_page_length": 1,
		},
	)
	return rows[0]["name"]


def save_component(page, component_id, data):
	"""Saving a component queues a cache clear and locks the doc until the worker runs it."""
	for attempt in range(20):
		try:
			return api(page, "put", f"Builder Component/{component_id}", data=data)
		except AssertionError as error:
			if "DocumentLockedError" not in str(error) or attempt == 19:
				raise
			time.sleep(1)


def scratch_component(page, component_id, name, definition, for_page, data_script=None):
	if api(page, "get", "Builder Component", params={"filters": json.dumps({"name": component_id})}):
		return
	api(
		page,
		"post",
		"Builder Component",
		data={
			"component_id": component_id,
			"component_name": name,
			"block": json.dumps(definition),
			"for_web_page": for_page,
			"component_data_script": data_script or "",
		},
	)


def instances_blocks(page, card, country_list):
	card_version = latest_version(page, CARD_ID)
	list_version = latest_version(page, LIST_ID)
	cards = container(
		"Plans",
		[
			instance(card, CARD_ID, card_version),
			instance(card, CARD_ID, card_version, {"title": "Pro", "price": 49, "featured": True, "accent": "#059669"}),
		],
		{"flexDirection": "row", "gap": "24px"},
	)
	return [root([cards, instance(country_list, LIST_ID, list_version, {"limit": 4})])]


def setup(page):
	scratch_page(page, CARD_PAGE, "docs-components-card", [root([plain_card()])])
	instances_page = scratch_page(page, INSTANCES_PAGE, "docs-components-instances", [root([])])
	if api(page, "get", "Builder Component", params={"filters": json.dumps({"name": CARD_ID})}):
		return
	card, country_list = card_definition(), list_definition()
	scratch_component(page, CARD_ID, CARD_NAME, card, instances_page)
	scratch_component(page, LIST_ID, LIST_NAME, country_list, instances_page, LIST_SCRIPT)
	blocks = json.dumps(instances_blocks(page, card, country_list))
	api(page, "put", f"Builder Page/{instances_page}", data={"blocks": blocks, "draft_blocks": blocks})
	# a later change to the card leaves the pinned instances one version behind
	card["children"][1]["baseStyles"]["fontSize"] = "24px"
	save_component(page, CARD_ID, {"block": json.dumps(card)})


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def clip_around(page, x, y, width, height):
	clip = {
		"x": max(min(x, VIEWPORT["width"] - width), 0),
		"y": max(min(y, VIEWPORT["height"] - height), 0),
		"width": width,
		"height": height,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=clip)))


def layer(page, label, index=0):
	return page.locator(LEFT_PANEL).locator(".layer-label", has_text=label).nth(index)


def edit_component(page, name):
	"""Open the component on the canvas from the Components tab."""
	open_tab(page, 2)
	page.locator(LEFT_PANEL).locator(".user-component", has_text=name).first.dblclick()
	page.wait_for_selector("text=Save Component")
	settle(page, 2500)


def select_fragment_block(page, text):
	page.locator(f"{VISIBLE_CANVAS} [data-block-id]", has_text=text).last.click(force=True)
	page.wait_for_timeout(500)


def property_row(page, label):
	return page.locator(RIGHT_PANEL).locator("[data-property]", has=page.get_by_text(label, exact=True)).first


# Components, explained


@shot(SECTION, "overview-1")
def instance_in_layers(page):
	open_editor(page)
	open_tab(page, 1)
	layer(page, "Fronds Navbar").click()
	settle(page, 1000)
	save(grab(page), SECTION, "overview-1")


# Create and reuse a component


@shot(SECTION, "create-component-1")
def save_as_component_dialog(page):
	setup(page)
	open_editor(page, CARD_PAGE)
	select_block(page, "Starter")
	open_tab(page, 1)
	layer(page, "Pricing card").click(button="right")
	page.wait_for_selector(MENU)
	page.locator(MENU).get_by_text("Save as Component", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 1000)
	save(grab(page, DIALOG), SECTION, "create-component-1")
	page.keyboard.press("Escape")


@shot(SECTION, "create-component-2")
def components_tab(page):
	open_editor(page)
	open_tab(page, 2)
	save(grab(page, LEFT_PANEL, height=260), SECTION, "create-component-2")


@shot(SECTION, "create-component-3")
def edit_component_mode(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	edit_component(page, CARD_NAME)
	save(grab(page), SECTION, "create-component-3")


@shot(SECTION, "create-component-4")
def update_badge(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	page.locator(f"{TOOLBAR} .lucide-arrow-up-circle").first.click()
	page.wait_for_selector("text=Update all")
	settle(page, 800)
	clip = {"x": VIEWPORT["width"] - 520, "y": 0, "width": 520, "height": 240}
	save(Image.open(io.BytesIO(page.screenshot(clip=clip))), SECTION, "create-component-4")
	page.keyboard.press("Escape")


@shot(SECTION, "create-component-5")
def instance_context_menu(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	select_block(page, "Pro")
	open_tab(page, 1)
	row = layer(page, CARD_NAME, 1)
	row.click()
	settle(page, 600)
	row.click(button="right")
	page.wait_for_selector(MENU)
	settle(page, 600)
	box = row.bounding_box()
	save(clip_around(page, box["x"] - 120, box["y"] - 40, 560, 460), SECTION, "create-component-5")
	page.keyboard.press("Escape")


# Component props


@shot(SECTION, "props-1")
def props_editor(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	edit_component(page, CARD_NAME)
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name="Add", exact=True).click()
	page.wait_for_selector(".props-popover-content")
	settle(page, 800)
	panel = page.locator(LEFT_PANEL).bounding_box()
	popover = page.locator(".props-popover-content").bounding_box()
	save(clip_around(page, panel["x"], popover["y"] + popover["height"] - 560, 760, 580), SECTION, "props-1")
	page.keyboard.press("Escape")


@shot(SECTION, "props-2")
def set_dynamic_value(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	edit_component(page, CARD_NAME)
	select_fragment_block(page, "Starter")
	row = property_row(page, "Content")
	row.locator(".lucide-plus-circle").first.click()
	page.wait_for_selector(MENU)
	page.locator(MENU).get_by_text("Set Dynamic Value", exact=True).click()
	page.wait_for_selector("text=Set Dynamic Value")
	settle(page, 800)
	save(grab(page), SECTION, "props-2")
	page.keyboard.press("Escape")


@shot(SECTION, "props-3")
def component_options(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	select_block(page, "Pro")
	open_tab(page, 1)
	layer(page, CARD_NAME, 1).click()
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, from_text="Component Options", height=200), SECTION, "props-3")


# Component scripts and scoped CSS


@shot(SECTION, "scripts-and-css-1")
def client_script_dialog(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	edit_component(page, CARD_NAME)
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name="Client Script", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	save(grab(page, DIALOG), SECTION, "scripts-and-css-1")
	page.keyboard.press("Escape")


# Components with their own data


@shot(SECTION, "component-data-1")
def data_script_dialog(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	edit_component(page, LIST_NAME)
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name="Data Script", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 2000)
	save(grab(page, DIALOG), SECTION, "component-data-1")
	page.keyboard.press("Escape")


@shot(SECTION, "component-data-2")
def list_instance_on_canvas(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE)
	select_block(page, "Countries")
	open_tab(page, 1)
	layer(page, LIST_NAME).click()
	settle(page, 1500)
	save(grab(page), SECTION, "component-data-2")


@shot(SECTION, "components-cleanup")
def cleanup(page):
	"""Delete the scratch pages, the folder and both scratch components. Run last."""
	# the components link to the instances page, so they go first
	for component_id in (CARD_ID, LIST_ID):
		if api(page, "get", "Builder Component", params={"filters": json.dumps({"name": component_id})}):
			api(page, "delete", f"Builder Component/{component_id}")
	# deleting a component leaves its Component Version snapshots behind
	versions = api(
		page,
		"get",
		"Builder Snapshot",
		params={"filters": json.dumps([["reference_name", "in", [CARD_ID, LIST_ID]]])},
	)
	for doc in versions:
		api(page, "delete", f"Builder Snapshot/{doc['name']}")
	pages = api(page, "get", "Builder Page", params={"filters": json.dumps({"project_folder": FOLDER})})
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	for doc in folders:
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
