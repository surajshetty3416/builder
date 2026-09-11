"""Dynamic content screenshots. One @shot per frame, named <slug>-<n>.

Every frame needs page data, so the shots copy two Keys pages into the folder
"Docs reshoot dynamic-content" on first use: the listings page, fed by a data
script whose rows drive a collection, and the Casa Branca page as a protected
detail page on the dynamic route docs-listing/:slug. Run the
"dynamic-content-cleanup" shot last to remove them.
"""

import json

from capture import (
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	grab,
	open_editor,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "dynamic-content"
GROUP = "Keys"
FOLDER = "Docs reshoot dynamic-content"
LISTINGS = "Docs dynamic-content listings"
LISTING = "Docs dynamic-content listing"
KEYS_LISTINGS = "Keys - Homes in Lisbon"
KEYS_LISTING = "Casa Branca - ₹7.8 Cr"
POPOVER = "div.w-72.flex-col"

LIST_SCRIPT = """data.listings = [
    {"name": "Casa Branca", "town": "Cascais", "price": "₹7.8 Cr",
     "rooms": "3 bed · 2 bath · 145 m²", "slug": "casa-branca",
     "photo": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800"},
    {"name": "The Dusk House", "town": "Sintra", "price": "₹6.4 Cr",
     "rooms": "4 bed · 3 bath · 190 m²", "slug": "the-dusk-house",
     "photo": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800"},
    {"name": "Pátio 12", "town": "Alfama, Lisbon", "price": "₹5.2 Cr",
     "rooms": "2 bed · 1 bath · 96 m²", "slug": "patio-12",
     "photo": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800"},
    {"name": "Villa Norte", "town": "Estoril", "price": "₹8.9 Cr",
     "rooms": "4 bed · 4 bath · 240 m²", "slug": "villa-norte",
     "photo": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800"},
    {"name": "The Black House", "town": "Comporta", "price": "₹7.1 Cr",
     "rooms": "3 bed · 2 bath · 165 m²", "slug": "the-black-house",
     "photo": "https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?w=800"},
    {"name": "Casa Módulo", "town": "Almada", "price": "₹4.3 Cr",
     "rooms": "2 bed · 2 bath · 110 m²", "slug": "casa-modulo",
     "photo": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=800"},
]
for listing in data.listings:
    listing["route"] = "/docs-listing/" + listing["slug"]
data.heading = f"{len(data.listings)} homes on the book this week."
"""

DETAIL_SCRIPT = """listings = [
    {"slug": "casa-branca", "name": "Casa Branca", "town": "Cascais", "price": "₹7.8 Cr"},
    {"slug": "the-dusk-house", "name": "The Dusk House", "town": "Sintra", "price": "₹6.4 Cr"},
]
matches = [row for row in listings if row["slug"] == frappe.form_dict.slug]
if matches:
    data.listing = matches[0]
    data.title = matches[0]["name"]
else:
    redirect("/docs-listings")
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


def bound(key, property="innerHTML", type="key"):
	return {"key": key, "type": type, "property": property, "comesFrom": "dataScript"}


def find(blocks, block_name):
	for block in blocks:
		if block.get("blockName") == block_name:
			return block
		found = find(block.get("children") or [], block_name)
		if found:
			return found


def bind(blocks, bindings):
	for block_name, data_key in bindings.items():
		find(blocks, block_name)["dataKey"] = data_key


def list_blocks(blocks):
	rows = find(blocks, "Section · Listing Rows")
	row = rows["children"][0]
	rows.update(children=[row], isRepeaterBlock=True, dataKey={"key": "listings", "comesFrom": "dataScript"})
	row["blockName"] = "Listing"
	find(blocks, "Listing Photo · Casa Branca")["blockName"] = "Listing Photo"
	photo = find(blocks, "Listing Photo · Casa Branca · Image")
	photo.update(blockName="Listing Photo Image", dynamicValues=[bound("name", "alt", "attribute")])
	bind(
		blocks,
		{
			"LH Title": bound("heading"),
			"Listing": bound("route", "href", "attribute"),
			"Listing Photo Image": bound("photo", "src", "attribute"),
			"Row Name": bound("name"),
			"Row Meta": bound("rooms"),
			"Row Loc": bound("town"),
			"Row Price": bound("price"),
		},
	)
	return blocks


def detail_blocks(blocks):
	bind(
		blocks,
		{
			"Prop Name": bound("listing.name"),
			"Prop Ref": bound("listing.town"),
			"Prop Price": bound("listing.price"),
		},
	)
	return blocks


def ensure_folder(page):
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "frappe.client.insert", doc={"doctype": "Builder Project Folder", "folder_name": FOLDER})


def scratch_page(page, title, source, edit_blocks, **fields):
	ensure_folder(page)
	found = names(page, "Builder Page", page_title=title, project_folder=FOLDER)
	if found:
		return found[0]
	source_name = names(page, "Builder Page", page_title=source, project_folder=GROUP)[0]
	doc = call(page, "builder.api.duplicate_page", page_name=source_name)
	blocks = edit_blocks(json.loads(doc.get("draft_blocks") or doc["blocks"]))
	values = dict(page_title=title, project_folder=FOLDER, draft_blocks=json.dumps(blocks), **fields)
	call(page, "frappe.client.set_value", doctype="Builder Page", name=doc["name"], fieldname=values)
	return doc["name"]


def setup(page):
	scratch_page(page, LISTINGS, KEYS_LISTINGS, list_blocks, route="docs-listings", page_data_script=LIST_SCRIPT)
	scratch_page(
		page,
		LISTING,
		KEYS_LISTING,
		detail_blocks,
		route="docs-listing/:slug",
		page_data_script=DETAIL_SCRIPT,
		authenticated_access=1,
		disable_indexing=1,
	)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def layer(page, label):
	return page.locator(LEFT_PANEL).locator(".block-layer-item").filter(
		has=page.locator(".layer-label", has_text=label)
	).last


@shot(SECTION, "data-script-1")
def data_script_editor(page):
	setup(page)
	open_editor(page, LISTINGS, folder=FOLDER)
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name="Data Script").click()
	page.wait_for_selector(DIALOG)
	settle(page, 2000)
	save(grab(page, DIALOG), SECTION, "data-script-1")


@shot(SECTION, "binding-data-1")
def data_key_section(page):
	setup(page)
	open_editor(page, LISTINGS, folder=FOLDER)
	select_block(page, "homes on the book this week.")
	page.locator(RIGHT_PANEL).get_by_text("Data Key", exact=True).first.scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Data Key", height=150), SECTION, "binding-data-1")


@shot(SECTION, "collections-1")
def collection_on_canvas(page):
	setup(page)
	open_editor(page, LISTINGS, folder=FOLDER)
	open_tab(page, 1)
	layer(page, "Main").locator(".lucide-chevron-right").first.click()
	settle(page, 500)
	layer(page, "Section · Listing Rows").locator(".layer-label").first.click()
	settle(page, 1000)
	save(grab(page), SECTION, "collections-1")


@shot(SECTION, "dynamic-routes-1")
def route_popover(page):
	setup(page)
	open_editor(page, LISTING, folder=FOLDER)
	page.locator(f"{TOOLBAR} > div:nth-child(2)").click()
	page.wait_for_selector("text=URL Variables")
	page.locator(POPOVER).locator("input").last.fill("casa-branca")
	page.keyboard.press("Tab")
	settle(page, 1500)
	save(grab(page, POPOVER, padding=24), SECTION, "dynamic-routes-1")


@shot(SECTION, "protected-pages-1")
def protected_switch(page):
	setup(page)
	open_editor(page, LISTING, folder=FOLDER)
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	page.locator(DIALOG).get_by_text("Prevent search engines from indexing this page").scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Protected Page", height=150), SECTION, "protected-pages-1")


@shot(SECTION, "dynamic-content-cleanup")
def cleanup(page):
	"""Delete the scratch pages, the client scripts duplicate_page cloned, and the folder. Run last."""
	pages = names(page, "Builder Page", project_folder=FOLDER)
	for name in pages:
		doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
		call(page, "frappe.client.delete", doctype="Builder Page", name=name)
		for row in doc["client_scripts"]:
			call(page, "frappe.client.delete", doctype="Builder Client Script", name=row["builder_script"])
	if names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "builder.api.delete_folder", folder_name=FOLDER)
	print(f"deleted {len(pages)} scratch pages")
