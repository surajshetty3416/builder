"""Dynamic content screenshots. One @shot per frame, named <slug>-<n>.

Every frame needs page data, so the shots build two scratch pages in the folder
"Docs dynamic-content" on first use: a list of countries fed by a data script
with a collection bound to it, and a protected detail page on the dynamic route
docs-country/:code. Run the "dynamic-content-cleanup" shot last to remove them.
"""

import json
import uuid

from capture import (
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	api,
	grab,
	open_editor,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "dynamic-content"
FOLDER = "Docs dynamic-content"
COUNTRIES = f"{FOLDER} countries"
COUNTRY = f"{FOLDER} country"
POPOVER = "div.w-72.flex-col"

LIST_SCRIPT = """data.heading = "Countries"
data.countries = frappe.db.get_all(
    "Country",
    fields=["name", "code"],
    order_by="name asc",
    limit_page_length=6,
)
for country in data.countries:
    country.route = "/docs-country/" + country.code
"""

DETAIL_SCRIPT = """code = frappe.form_dict.code
rows = frappe.db.get_all(
    "Country",
    filters={"code": code},
    fields=["name", "code", "time_zones"],
    limit_page_length=1,
)
if not rows:
    redirect("/docs-countries")
data.country = rows[0]
data.title = rows[0].name
"""


def block_id():
	return uuid.uuid4().hex[:8]


def bound(key, property="innerHTML", type="key"):
	return {"key": key, "type": type, "property": property, "comesFrom": "dataScript"}


def text(element, html, data_key=None, **styles):
	block = {"element": element, "blockId": block_id(), "innerHTML": html, "baseStyles": styles}
	if data_key:
		block["dataKey"] = data_key
	return block


def container(children, styles=None, **extra):
	block = {
		"element": "div",
		"blockId": block_id(),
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
		"gap": "24px",
		"fontFamily": "Inter",
	}
	return {"element": "div", "originalElement": "body", "blockId": "root", "baseStyles": styles, "children": children}


def list_blocks():
	card = container(
		[
			text("p", "Country name", bound("name"), fontSize="18px", fontWeight="600"),
			text("p", "xx", bound("code"), fontSize="14px", color="#6b7280"),
			{
				"element": "a",
				"blockId": block_id(),
				"innerHTML": "Open",
				"attributes": {"href": "#"},
				"dataKey": bound("route", "href", "attribute"),
				"baseStyles": {"fontSize": "14px", "color": "#2563eb", "textDecoration": "underline"},
			},
		],
		{
			"flexDirection": "row",
			"alignItems": "center",
			"gap": "16px",
			"padding": "16px",
			"borderWidth": "1px",
			"borderStyle": "solid",
			"borderColor": "#e5e7eb",
			"borderRadius": "8px",
			"width": "520px",
		},
		blockName="card",
	)
	collection = container(
		[card],
		{"gap": "12px", "width": "520px", "height": "fit-content"},
		isRepeaterBlock=True,
		dataKey={"key": "countries", "comesFrom": "dataScript"},
		blockName="repeater",
	)
	return [
		root(
			[
				text("h1", "Countries", bound("heading"), fontSize="40px", fontWeight="700"),
				text("p", "A list rendered from a data script.", fontSize="16px", color="#6b7280"),
				collection,
			]
		)
	]


def detail_blocks():
	return [
		root(
			[
				text("h1", "Country", bound("country.name"), fontSize="40px", fontWeight="700"),
				text("p", "code", bound("country.code"), fontSize="16px", color="#6b7280"),
				text("p", "time zones", bound("country.time_zones"), fontSize="16px"),
			]
		)
	]


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def scratch_page(page, title, route, blocks, script, **fields):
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
		"page_data_script": script,
		**fields,
	}
	return api(page, "post", "Builder Page", data=doc)["name"]


def setup(page):
	scratch_page(page, COUNTRIES, "docs-countries", list_blocks(), LIST_SCRIPT)
	scratch_page(
		page, COUNTRY, "docs-country/:code", detail_blocks(), DETAIL_SCRIPT, authenticated_access=1, disable_indexing=1
	)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


@shot(SECTION, "data-script-1")
def data_script_editor(page):
	setup(page)
	open_editor(page, COUNTRIES)
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name="Data Script").click()
	page.wait_for_selector(DIALOG)
	settle(page, 2000)
	save(grab(page, DIALOG), SECTION, "data-script-1")


@shot(SECTION, "binding-data-1")
def data_key_section(page):
	setup(page)
	open_editor(page, COUNTRIES)
	select_block(page, "Countries")
	page.locator(RIGHT_PANEL).get_by_text("Data Key", exact=True).first.scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Data Key", height=150), SECTION, "binding-data-1")


@shot(SECTION, "collections-1")
def collection_on_canvas(page):
	setup(page)
	open_editor(page, COUNTRIES)
	open_tab(page, 1)
	page.locator(LEFT_PANEL).get_by_text("repeater", exact=True).first.click()
	settle(page, 1000)
	save(grab(page), SECTION, "collections-1")


@shot(SECTION, "dynamic-routes-1")
def route_popover(page):
	setup(page)
	open_editor(page, COUNTRY)
	page.locator(f"{TOOLBAR} > div:nth-child(2)").click()
	page.wait_for_selector("text=URL Variables")
	page.locator(POPOVER).locator("input").last.fill("in")
	page.keyboard.press("Tab")
	settle(page, 1500)
	save(grab(page, POPOVER, padding=24), SECTION, "dynamic-routes-1")


@shot(SECTION, "protected-pages-1")
def protected_switch(page):
	setup(page)
	open_editor(page, COUNTRY)
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	page.locator(DIALOG).get_by_text("Prevent search engines from indexing this page").scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Protected Page", height=150), SECTION, "protected-pages-1")


@shot(SECTION, "dynamic-content-cleanup")
def cleanup(page):
	"""Delete the scratch pages and folder. Run last."""
	pages = api(page, "get", "Builder Page", params={"filters": json.dumps({"project_folder": FOLDER})})
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	for doc in folders:
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
