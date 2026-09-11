"""collections-1: a container holding one listing becomes a collection, picks a key, and repeats for six records."""

import json

from harness import copy_page, open_page, record

from capture import LEFT_PANEL, RIGHT_PANEL

MENU = "[role='menu']"


def named(block, name):
	if block.get("blockName") == name:
		return block
	for child in block.get("children") or []:
		found = named(child, name)
		if found:
			return found


def text_of(block, name):
	return named(block, name)["innerHTML"]


def bind(block, key, property="innerHTML", type="key"):
	block["dataKey"] = {"key": key, "type": type, "property": property, "comesFrom": "dataScript"}


def listing(row):
	photo = row["children"][0]["children"][0]
	return {
		"name": text_of(row, "Row Name"),
		"meta": text_of(row, "Row Meta"),
		"town": text_of(row, "Row Loc"),
		"price": text_of(row, "Row Price"),
		"photo": photo["attributes"]["src"],
	}


def setup(site):
	"""Keep the first listing row, bind its blocks to record fields, and feed six records from a data script."""
	name = copy_page(site, "Keys", "Keys - Homes in Lisbon", "Collections")
	doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
	blocks = json.loads(doc["draft_blocks"])
	rows = named(blocks[0], "Section · Listing Rows")
	listings = [listing(row) for row in rows["children"]]
	first = rows["children"][0]
	for block, key in (("Row Name", "name"), ("Row Meta", "meta"), ("Row Loc", "town"), ("Row Price", "price")):
		bind(named(first, block), key)
	bind(first["children"][0]["children"][0], "photo", "src", "attribute")
	rows["children"] = [first]
	script = "data.listings = " + json.dumps(listings, indent=1, ensure_ascii=False)
	site.set_value("Builder Page", name, draft_blocks=json.dumps(blocks), page_data_script=script)
	return {"name": name, "rows": rows["blockId"], "name_block": named(first, "Row Name")["blockId"]}


def element(page, block_id):
	return page.locator(f".canvas[data-breakpoint='desktop'] [data-block-id='{block_id}']").first


def zoom_canvas(page, x, y, deltas):
	page.mouse.move(x, y)
	page.keyboard.down("Control")
	for delta in deltas:
		page.mouse.wheel(0, delta)
		page.wait_for_timeout(300)
	page.keyboard.up("Control")
	page.wait_for_timeout(800)


def storyline(rec, state):
	page = rec.pg
	open_page(page, state["name"])
	rows = element(page, state["rows"])
	x, y = rec.center(rows.bounding_box())
	zoom_canvas(page, x, y, [-30, -10])
	page.mouse.wheel(0, rows.bounding_box()["y"] - 190)
	page.wait_for_timeout(1500)

	rec.jump(760, 780)
	rec.cap()
	rec.still(60)
	nx, ny = rec.center(element(page, state["name_block"]).bounding_box())
	rec.move_to(nx, ny, 40)
	rec.still(6)
	rec.click(nx, ny)
	rec.hold(16)
	layer = page.locator(LEFT_PANEL).locator(f"[data-block-layer-id='{state['rows']}'] .layer-label").first
	lx, ly = rec.center(layer.bounding_box())
	rec.move_to(lx, ly, 44)
	rec.still(8)
	rec.click(lx, ly, button="right")
	rec.hold(16)
	item = page.locator(MENU).get_by_text("Convert to Collection", exact=True)
	ix, iy = rec.center(item.bounding_box())
	rec.move_to(ix, iy, 30)
	rec.still(36)
	rec.click(ix, iy)
	rec.hold(24)
	rec.still(30)

	rec.cam(1.2, (960, 380))
	key = page.locator(RIGHT_PANEL).get_by_placeholder("Select a collection")
	kx, ky = rec.center(key.bounding_box())
	rec.move_to(kx, ky, 50)
	rec.still(8)
	rec.click(kx, ky)
	rec.hold(20)
	option = page.get_by_role("option", name="listings")
	ox, oy = rec.center(option.bounding_box())
	rec.move_to(ox, oy, 26)
	rec.still(24)
	rec.click(ox, oy)
	rec.live(ms=900)
	rec.still(100)
	rec.cam(1.0, (720, 450))
	rec.jump(1100, 700)
	rec.still(130)


if __name__ == "__main__":
	record("collections-1", "dynamic-content", storyline, setup)
