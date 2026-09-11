"""Components screenshots. One @shot per frame, named <slug>-<n>.

Frames are shot on the Mono template group. Its Work page and the Mono Navbar
and Mono Footer components are used read-only. Everything else lives in the
folder "Docs reshoot components": a copy of Mono Work whose project card is
saved as a component, and a copy of Mono Contact holding pinned instances of two
scratch components (a card with props, a script and CSS; a country list with a
data script and a collection), listed only on that page. The card component is
changed once after the instances are pinned so the page shows the update badge.
Run "components-cleanup" last to remove the pages, their cloned client scripts,
the folder, both components and their versions.
"""

import io
import json
import re
import time
import uuid

from PIL import Image

from capture import (
	delete_scratch_script,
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
	settle,
	shot,
)

SECTION = "components"
GROUP = "Mono"
MONO_WORK = "Work"
MONO_CONTACT = "Contact"
FOLDER = "Docs reshoot components"
WORK_PAGE = "Docs components Work"
INSTANCES_PAGE = "Docs components Instances"
CARD_ID = "docs_components_card"
CARD_NAME = "Docs components Card"
LIST_ID = "docs_components_country_list"
LIST_NAME = "Docs components Country list"
MENU = "[role='menu']"
VISIBLE_CANVAS = ".canvas-container:visible .canvas"

DISPLAY = "Space Grotesk"
FONT = "Inter"
SURFACE = "var(--089070d1-457a-4e8d-a928-971554005844, #FFFFFF)"
INK = "var(--d6644bcb-e9fe-43a3-b3d2-5c6f8d3a4e16, #14140F)"
MUTED = "var(--71911d82-22b2-4753-bddf-b2d6726a820d, #6B6B61)"
BORDER = "var(--bdea6039-60bc-445e-9f9e-5c82000b5839, #E7E6DE)"
ACCENT = "#7E9B1C"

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


CARD_STYLES = {
	"gap": "12px",
	"padding": "28px",
	"width": "280px",
	"borderWidth": "1px",
	"borderStyle": "solid",
	"borderColor": BORDER,
	"borderRadius": "16px",
	"backgroundColor": SURFACE,
	"color": INK,
}
BUTTON_STYLES = {
	"display": "flex",
	"justifyContent": "center",
	"marginTop": "8px",
	"padding": "12px 18px",
	"borderRadius": "999px",
	"backgroundColor": ACCENT,
	"color": "#FFFFFF",
	"fontFamily": FONT,
	"fontSize": "14px",
	"fontWeight": "500",
	"textDecoration": "none",
}
HEADING_STYLES = {"fontFamily": DISPLAY, "fontWeight": "500", "letterSpacing": "-0.03em", "lineHeight": "1.1"}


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
			"accent": prop("Accent color", "color", ACCENT),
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
					"fontSize": "11px",
					"fontWeight": "500",
					"letterSpacing": "0.1em",
					"textTransform": "uppercase",
					"color": "#4B5E0F",
					"backgroundColor": "#EDF2D6",
					"padding": "3px 10px",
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
				"baseStyles": {"fontSize": "26px", **HEADING_STYLES},
			},
			{
				"element": "p",
				"blockId": "card_price",
				"blockName": "Price",
				"classes": ["card-price"],
				"innerHTML": "$19 / month",
				"baseStyles": {"fontSize": "32px", **HEADING_STYLES},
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
			"alignItems": "baseline",
			"paddingTop": "14px",
			"paddingBottom": "14px",
			"borderTopWidth": "1px",
			"borderTopStyle": "solid",
			"borderTopColor": BORDER,
		},
		"children": [
			{
				"element": "p",
				"blockId": "list_name",
				"blockName": "Name",
				"innerHTML": "Country",
				"dataKey": from_component("name"),
				"baseStyles": {"fontSize": "17px", **HEADING_STYLES},
			},
			{
				"element": "p",
				"blockId": "list_code",
				"blockName": "Code",
				"innerHTML": "xx",
				"dataKey": from_component("code"),
				"baseStyles": {"fontSize": "12px", "letterSpacing": "0.1em", "textTransform": "uppercase", "color": MUTED},
			},
		],
	}
	return {
		"element": "div",
		"blockId": "list_root",
		"blockName": "Country list",
		"baseStyles": {
			"display": "flex",
			"flexDirection": "column",
			"fontFamily": FONT,
			**CARD_STYLES,
			"gap": "8px",
			"width": "584px",
		},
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
				"baseStyles": {"fontSize": "26px", **HEADING_STYLES},
			},
			{
				"element": "p",
				"blockId": "list_summary",
				"blockName": "Summary",
				"innerHTML": "0 countries",
				"dataKey": from_component("summary"),
				"baseStyles": {"fontSize": "14px", "color": MUTED, "marginBottom": "8px"},
			},
			{
				"element": "div",
				"blockId": "list_rows",
				"blockName": "Rows",
				"isRepeaterBlock": True,
				"dataKey": {"key": "rows", "comesFrom": "componentData"},
				"baseStyles": {"display": "flex", "flexDirection": "column"},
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
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "frappe.client.insert", doc={"doctype": "Builder Project Folder", "folder_name": FOLDER})


def scratch_page(page, title, route, source):
	"""Copy a Mono page into the scratch folder once."""
	ensure_folder(page)
	found = names(page, "Builder Page", page_title=title, project_folder=FOLDER)
	if found:
		return found[0]
	source_name = names(page, "Builder Page", page_title=source, project_folder=GROUP)[0]
	name = call(page, "builder.api.duplicate_page", page_name=source_name)["name"]
	values = dict(page_title=title, route=route, project_folder=FOLDER)
	call(page, "frappe.client.set_value", doctype="Builder Page", name=name, fieldname=values)
	return name


def latest_version(page, component_id):
	rows = call(
		page,
		"frappe.client.get_list",
		doctype="Builder Snapshot",
		filters={
			"reference_doctype": "Builder Component",
			"reference_name": component_id,
			"snapshot_type": "Component Version",
		},
		order_by="creation desc",
		limit_page_length=1,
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
	if names(page, "Builder Component", name=component_id):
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


def plans_section(page, card, country_list):
	card_version = latest_version(page, CARD_ID)
	list_version = latest_version(page, LIST_ID)
	pro = {"title": "Pro", "price": 49, "featured": True, "accent": "#14140F"}
	cards = container(
		"Plans",
		[instance(card, CARD_ID, card_version), instance(card, CARD_ID, card_version, pro)],
		{"flexDirection": "row", "gap": "24px"},
	)
	styles = {"alignItems": "center", "gap": "48px", "width": "100%", "paddingTop": "96px", "paddingBottom": "32px"}
	return container("Section · Plans", [cards, instance(country_list, LIST_ID, list_version, {"limit": 4})], styles)


def place_instances(page, name, card, country_list):
	"""Put the instances right under the Mono Navbar so they show at the default zoom."""
	doc = api(page, "get", f"Builder Page/{name}")
	blocks = json.loads(doc.get("draft_blocks") or doc["blocks"])
	blocks[0]["children"].insert(1, plans_section(page, card, country_list))
	api(page, "put", f"Builder Page/{name}", data={"draft_blocks": json.dumps(blocks)})


def setup(page):
	scratch_page(page, WORK_PAGE, "docs-components-work", MONO_WORK)
	instances_page = scratch_page(page, INSTANCES_PAGE, "docs-components-instances", MONO_CONTACT)
	if names(page, "Builder Component", name=CARD_ID):
		return
	card, country_list = card_definition(), list_definition()
	scratch_component(page, CARD_ID, CARD_NAME, card, instances_page)
	scratch_component(page, LIST_ID, LIST_NAME, country_list, instances_page, LIST_SCRIPT)
	place_instances(page, instances_page, card, country_list)
	# a later change to the card leaves the pinned instances one version behind
	card["children"][1]["baseStyles"]["fontSize"] = "28px"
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


def exactly(text):
	return re.compile(f"^{re.escape(text)}$")


def select_text(page, text, canvas=".canvas"):
	"""Mono copy is full of words like Project, so match the whole text of a block."""
	page.locator(f"{canvas} [data-block-id]").filter(has_text=exactly(text)).last.click(force=True)
	page.wait_for_timeout(500)


def edit_component(page, name):
	"""Open the component on the canvas from the Components tab."""
	open_tab(page, 2)
	page.locator(LEFT_PANEL).locator(".user-component", has_text=name).first.dblclick()
	page.wait_for_selector("text=Save Component")
	settle(page, 2500)


def property_row(page, label):
	return page.locator(RIGHT_PANEL).locator("[data-property]", has=page.get_by_text(label, exact=True)).first


# Components, explained


@shot(SECTION, "overview-1")
def instance_in_layers(page):
	open_editor(page, MONO_WORK, folder=GROUP)
	open_tab(page, 1)
	layer(page, "Mono Navbar").click()
	settle(page, 1000)
	save(grab(page), SECTION, "overview-1")


# Create and reuse a component


@shot(SECTION, "create-component-1")
def save_as_component_dialog(page):
	setup(page)
	open_editor(page, WORK_PAGE, folder=FOLDER)
	select_text(page, "Nova - personal banking, unboxed")
	open_tab(page, 1)
	layer(page, "Project · Nova").click(button="right")
	page.wait_for_selector(MENU)
	page.locator(MENU).get_by_text("Save as Component", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 1000)
	save(grab(page, DIALOG), SECTION, "create-component-1")
	page.keyboard.press("Escape")


@shot(SECTION, "create-component-2")
def components_tab(page):
	open_editor(page, MONO_WORK, folder=GROUP)
	open_tab(page, 2)
	# the list holds every group's components, newest first, so crop down to Mono's pair
	footer = page.locator(LEFT_PANEL).locator(".user-component", has_text="Mono Footer").first.bounding_box()
	panel = page.locator(LEFT_PANEL).bounding_box()
	height = footer["y"] + footer["height"] + 4 - panel["y"]
	save(grab(page, LEFT_PANEL, height=height), SECTION, "create-component-2")


@shot(SECTION, "create-component-3")
def edit_component_mode(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
	edit_component(page, CARD_NAME)
	# the list holds every group's components, so filter it down to the scratch pair
	page.locator(LEFT_PANEL).get_by_placeholder("Search component").fill("Docs components")
	settle(page, 800)
	save(grab(page), SECTION, "create-component-3")


@shot(SECTION, "create-component-4")
def update_badge(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
	page.locator(f"{TOOLBAR} .lucide-arrow-up-circle").first.click()
	page.wait_for_selector("text=Update all")
	settle(page, 800)
	clip = {"x": VIEWPORT["width"] - 520, "y": 0, "width": 520, "height": 240}
	save(Image.open(io.BytesIO(page.screenshot(clip=clip))), SECTION, "create-component-4")
	page.keyboard.press("Escape")


@shot(SECTION, "create-component-5")
def instance_context_menu(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
	select_text(page, "Pro")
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
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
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
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
	edit_component(page, CARD_NAME)
	select_text(page, "Starter", VISIBLE_CANVAS)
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
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
	select_text(page, "Pro")
	open_tab(page, 1)
	layer(page, CARD_NAME, 1).click()
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, from_text="Component Options", height=200), SECTION, "props-3")


# Component scripts and scoped CSS


@shot(SECTION, "scripts-and-css-1")
def client_script_dialog(page):
	setup(page)
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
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
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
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
	open_editor(page, INSTANCES_PAGE, folder=FOLDER)
	select_text(page, "Countries")
	open_tab(page, 1)
	layer(page, LIST_NAME).click()
	settle(page, 1500)
	# selecting a deep layer scrolls the Layers tree sideways
	page.locator(LEFT_PANEL).evaluate("panel => panel.querySelectorAll('*').forEach(el => { el.scrollLeft = 0 })")
	settle(page, 300)
	save(grab(page), SECTION, "component-data-2")


@shot(SECTION, "components-cleanup")
def cleanup(page):
	"""Delete the scratch components and versions, pages, cloned client scripts and folder. Run last."""
	# the components link to the instances page, so they go first
	for component_id in names(page, "Builder Component", name=["in", [CARD_ID, LIST_ID]]):
		call(page, "frappe.client.delete", doctype="Builder Component", name=component_id)
	# deleting a component leaves its Component Version snapshots behind
	versions = names(page, "Builder Snapshot", reference_name=["in", [CARD_ID, LIST_ID]])
	pages = names(page, "Builder Page", project_folder=FOLDER)
	versions += names(page, "Builder Snapshot", reference_name=["in", pages]) if pages else []
	for name in versions:
		call(page, "frappe.client.delete", doctype="Builder Snapshot", name=name)
	for name in pages:
		doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
		call(page, "frappe.client.delete", doctype="Builder Page", name=name)
		for row in doc["client_scripts"]:
			delete_scratch_script(page, row["builder_script"])
	if names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "builder.api.delete_folder", folder_name=FOLDER)
	print(f"deleted {len(pages)} scratch pages and {len(versions)} snapshots")
