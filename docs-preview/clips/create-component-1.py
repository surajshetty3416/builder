"""create-component-1: two instances of a card; Edit Component, change the button label, Save Component, update the pinned instances."""

import json
import time
import uuid

from harness import copy_page, open_page, record

from capture import TOOLBAR

COMPONENT = "docs_clips_card"
MENU = "[role='menu']"


def block_id():
	return uuid.uuid4().hex[:10]


def text(element, html, name, **styles):
	return {"element": element, "blockId": block_id(), "blockName": name, "innerHTML": html, "baseStyles": styles, "children": []}


def card():
	button = text(
		"a",
		"Book a call",
		"Button",
		backgroundColor="#111111",
		color="#FFFFFF",
		padding="12px 22px",
		borderRadius="999px",
		fontSize="15px",
		fontWeight="500",
		width="fit-content",
		textDecoration="none",
	)
	button["attributes"] = {"href": "#"}
	return {
		"element": "div",
		"blockId": block_id(),
		"blockName": "Service card",
		"baseStyles": {
			"display": "flex",
			"flexDirection": "column",
			"gap": "14px",
			"padding": "32px",
			"width": "380px",
			"backgroundColor": "#FFFFFF",
			"borderWidth": "1px",
			"borderStyle": "solid",
			"borderColor": "#E4E4DE",
			"borderRadius": "18px",
			"fontFamily": "Inter",
		},
		"children": [
			text("h3", "Brand sprint", "Title", fontSize="28px", fontWeight="600", color="#111111", letterSpacing="-0.02em"),
			text("p", "Two weeks from blank page to a direction the whole team can back.", "Blurb", fontSize="16px", lineHeight="1.5", color="#6B6B66"),
			button,
		],
	}


def instance(definition, version, title=None):
	children = []
	for child in definition["children"]:
		ref = {"blockId": block_id(), "referenceBlockId": child["blockId"], "isChildOfComponent": COMPONENT, "children": []}
		if title and child["blockName"] == "Title":
			ref["innerHTML"] = title
		children.append(ref)
	return {
		"blockId": block_id(),
		"extendedFromComponent": COMPONENT,
		"componentVersion": version,
		"props": {},
		"baseStyles": {},
		"children": children,
	}


def latest_version(site):
	rows = site.call(
		"frappe.client.get_list",
		doctype="Builder Snapshot",
		filters={"reference_doctype": "Builder Component", "reference_name": COMPONENT, "snapshot_type": "Component Version"},
		fields=["name"],
		order_by="creation desc",
		limit_page_length=1,
	)
	return rows[0]["name"]


def setup(site):
	name = copy_page(site, "Mono", "Work", "Component")
	definition = card()
	site.insert(
		{
			"doctype": "Builder Component",
			"component_id": COMPONENT,
			"component_name": "Service card",
			"block": json.dumps(definition),
			"for_web_page": name,
		}
	)
	version = latest_version(site)
	doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
	blocks = json.loads(doc["draft_blocks"])
	first, second = instance(definition, version), instance(definition, version, "Full identity")
	section = {
		"element": "div",
		"blockId": block_id(),
		"blockName": "Section · Services",
		"baseStyles": {"display": "flex", "flexDirection": "row", "justifyContent": "center", "gap": "28px", "padding": "72px 40px"},
		"children": [first, second],
	}
	blocks[0]["children"].insert(1, section)
	site.set_value("Builder Page", name, draft_blocks=json.dumps(blocks))
	return {
		"site": site,
		"name": name,
		"instances": [first["blockId"], second["blockId"]],
		"section": section["blockId"],
		"button": definition["children"][2]["blockId"],
	}


def teardown(site):
	for attempt in range(20):
		try:
			if site.names("Builder Component", name=COMPONENT):
				site.delete("Builder Component", COMPONENT)
			break
		except Exception:
			time.sleep(1)
	for snapshot in site.names("Builder Snapshot", reference_name=COMPONENT):
		site.delete("Builder Snapshot", snapshot)


def element(page, block_id, breakpoint="desktop"):
	return page.locator(f".canvas[data-breakpoint='{breakpoint}'] [data-block-id='{block_id}']").first


def run(rec, state):
	page = rec.pg
	open_page(page, state["name"])
	section = element(page, state["section"]).bounding_box()
	page.mouse.move(section["x"] + section["width"] / 2, section["y"] + section["height"] / 2)
	page.keyboard.down("Control")
	page.mouse.wheel(0, -30)
	page.keyboard.up("Control")
	page.wait_for_timeout(800)
	section = element(page, state["section"]).bounding_box()
	page.mouse.wheel(0, section["y"] + section["height"] / 2 - 430)
	page.wait_for_timeout(1500)

	rec.jump(760, 800)
	rec.cap()
	rec.still(50)
	card = element(page, state["instances"][0]).bounding_box()
	x, y = card["x"] + 10, card["y"] + card["height"] - 10
	rec.move_to(x, y, 40)
	rec.still(6)
	rec.click(x, y, button="right")
	rec.hold(16)
	item = page.locator(MENU).get_by_text("Edit Component", exact=True)
	ix, iy = rec.center(item.bounding_box())
	rec.move_to(ix, iy, 30)
	rec.still(20)
	rec.click(ix, iy)
	save = page.get_by_role("button", name="Save Component")
	rec.live(until=lambda: save.is_visible())
	rec.hold(20)

	button = page.locator(f".canvas-container:visible [data-block-id='{state['button']}']").first
	fragment = page.locator(".canvas-container:visible [data-block-id]").first
	fx, fy = rec.center(fragment.bounding_box())
	rec.move_to(fx, fy, 30)
	rec.still(6)
	rec.hint("Ctrl+Scroll")
	page.keyboard.down("Control")
	for _ in range(12):
		page.mouse.wheel(0, -10)
		rec.hold(2)
	page.keyboard.up("Control")
	rec.live(ms=400)
	rec.still(16)
	bx, by = rec.center(button.bounding_box())
	rec.move_to(bx, by, 44)
	rec.still(8)
	rec.dblclick(bx, by)
	rec.hold(14)
	rec.press("Control+a", "Ctrl+A")
	rec.hold(8)
	rec.type_text("Start a project", per_char=3)
	rec.still(24)
	sx, sy = rec.center(save.bounding_box())
	rec.move_to(sx, sy, 44)
	rec.still(10)
	rec.click(sx, sy)
	badge = page.locator(f"{TOOLBAR} button:has(.lucide-arrow-up-circle)").first
	rec.live(until=lambda: badge.is_visible() and not save.is_visible())
	rec.hold(30)
	rec.still(30)

	ux, uy = rec.center(badge.bounding_box())
	rec.move_to(ux, uy, 50)
	rec.still(8)
	rec.click(ux, uy)
	rec.hold(20)
	update = page.get_by_role("button", name="Update all")
	ax, ay = rec.center(update.bounding_box())
	rec.move_to(ax, ay, 34)
	rec.still(20)
	rec.click(ax, ay)
	rec.live(until=lambda: not badge.is_visible())
	rec.hold(20)
	section = element(page, state["section"]).bounding_box()
	rec.cam(*rec.fit_zoom([section], margin=60, hi=1.35))
	rec.jump(section["x"] + section["width"] / 2, section["y"] + section["height"] - 20)
	rec.still(110)
	rec.cam(1.0, (720, 450))
	rec.still(30)


def storyline(rec, state):
	try:
		run(rec, state)
	finally:
		teardown(state["site"])


if __name__ == "__main__":
	record("create-component-1", "components", storyline, setup)
