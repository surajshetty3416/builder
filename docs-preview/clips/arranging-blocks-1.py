"""arranging-blocks-1: drag a card past its sibling in a three-column row, then into another container."""

import json

from harness import copy_page, open_page, record

from capture import LEFT_PANEL

DESKTOP = ".canvas[data-breakpoint='desktop']"


def named(block, name):
	if block.get("blockName") == name:
		return block
	for child in block.get("children") or []:
		found = named(child, name)
		if found:
			return found


def setup(site):
	"""Lay the four work covers out as three columns over one, so the second row has room to take a card.

	The covers are links, which drag with the source still shown and a squeezed ghost,
	so the copy makes them plain containers with pixel widths.
	"""
	name = copy_page(site, "Bureau", "BUREAU® · Brands impossible to ignore", "Arrange")
	doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
	blocks = json.loads(doc["draft_blocks"])
	first, second = named(blocks[0], "Work Row 1"), named(blocks[0], "Work Row 2")
	covers = first["children"] + second["children"]
	for cover in covers:
		cover["element"] = "div"
		cover.pop("attributes", None)
		cover["baseStyles"]["width"] = "364px"
	first["children"], second["children"] = covers[:3], covers[3:]
	site.set_value("Builder Page", name, draft_blocks=json.dumps(blocks))
	ids = [cover["blockId"] for cover in covers]
	brands = {cover["blockId"]: cover["children"][0]["children"][0]["blockId"] for cover in covers}
	return {
		"name": name,
		"covers": ids,
		"brands": brands,
		"row": second["blockId"],
		"section": named(blocks[0], "Section · Work")["blockId"],
	}


def element(page, block_id):
	return page.locator(f"{DESKTOP} [data-block-id='{block_id}']").first


def box(page, block_id):
	return element(page, block_id).bounding_box()


def select_card(rec, block_id, brand_id):
	page = rec.pg
	x, y = rec.center(box(page, brand_id))
	rec.move_to(x, y, 36)
	rec.still(6)
	rec.click(x, y)
	rec.hold(14)
	layer = page.locator(LEFT_PANEL).locator(f"[data-block-layer-id='{block_id}'] .layer-label").first
	lx, ly = rec.center(layer.bounding_box())
	rec.move_to(lx, ly, 40)
	rec.still(6)
	rec.click(lx, ly)
	rec.hold(14)


def grab(rec, block_id):
	x, y = rec.center(box(rec.pg, block_id))
	rec.move_to(x, y, 44)
	rec.still(8)
	rec.pg.mouse.down()
	rec.move_to(x + 10, y + 2, 8)


def drop(rec, x, y, frames):
	rec.move_to(x, y, frames)
	rec.hold(40)
	rec.pg.mouse.up()
	rec.hold(24)


def storyline(rec, state):
	page = rec.pg
	open_page(page, state["name"])
	volt, mellow, nord, bloom = state["covers"]
	section = box(page, state["section"])
	page.mouse.move(section["x"] + section["width"] / 2, section["y"] + section["height"] / 2)
	page.keyboard.down("Control")
	page.mouse.wheel(0, -30)
	page.keyboard.up("Control")
	page.wait_for_timeout(800)
	section = box(page, state["section"])
	page.mouse.wheel(0, section["y"] + section["height"] / 2 - 470)
	page.wait_for_timeout(1200)

	rec.jump(1100, 820)
	rec.cap()
	rec.still(36)

	select_card(rec, volt, state["brands"][volt])
	grab(rec, volt)
	a, b = box(page, mellow), box(page, nord)
	drop(rec, (a["x"] + a["width"] + b["x"]) / 2, a["y"] + a["height"] / 2, 72)
	rec.still(36)

	select_card(rec, nord, state["brands"][nord])
	grab(rec, nord)
	row, card = box(page, state["row"]), box(page, bloom)
	right = card["x"] + card["width"]
	drop(rec, right + (row["x"] + row["width"] - right) * 0.4, row["y"] + row["height"] / 2, 80)
	rec.jump(1100, 820)
	rec.still(80)


if __name__ == "__main__":
	record("arranging-blocks-1", "canvas-and-blocks", storyline, setup)
