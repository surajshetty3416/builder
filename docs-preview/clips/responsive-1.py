"""responsive-1: all three views; a desktop heading size cascades to tablet and mobile; a mobile-only direction change."""

import json

from harness import copy_page, open_page, record

from capture import BREAKPOINT_BAR, RIGHT_PANEL


# Ctrl+Shift+\\ arrives as key "|" from a real keyboard, so send the key the binding expects
HIDE_LEFT_PANEL = "document.dispatchEvent(new KeyboardEvent('keydown', {key: '\\\\', ctrlKey: true, shiftKey: true, bubbles: true}))"


def named(blocks, name):
	for block in blocks:
		if block.get("blockName") == name:
			return block
		found = named(block.get("children") or [], name)
		if found:
			return found


def setup(site):
	name = copy_page(site, "Lull", "Lull - A slow studio", "Responsive")
	doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
	blocks = json.loads(doc["draft_blocks"] or doc["blocks"])
	heading = named(blocks, "Hero Line 1")
	for key in ("tabletStyles", "mobileStyles"):
		(heading.get(key) or {}).pop("fontSize", None)
	site.set_value("Builder Page", name, draft_blocks=json.dumps(blocks))
	return {"name": name, "row": named(blocks, "Hero CTAs")["blockId"]}


def property_row(page, label):
	return page.locator(RIGHT_PANEL).locator("[data-property]", has=page.get_by_text(label, exact=True)).first


def reveal(rec, locator):
	locator.evaluate("el => el.scrollIntoView({block: 'center'})")
	rec.hold(8)


def storyline(rec, state):
	page = rec.pg
	open_page(page, state["name"])
	bar = page.locator(BREAKPOINT_BAR).locator("span")
	bar.nth(2).click()
	page.wait_for_timeout(800)
	bar.nth(3).click()
	page.wait_for_timeout(1500)
	page.evaluate(HIDE_LEFT_PANEL)
	page.wait_for_timeout(800)
	page.locator(".canvas-container div.fixed.bottom-12 div.cursor-pointer").click()
	page.wait_for_timeout(1000)
	page.mouse.move(582, 110)
	page.keyboard.down("Control")
	page.mouse.wheel(0, -17)
	page.keyboard.up("Control")
	page.wait_for_timeout(2000)

	rec.jump(600, 820)
	rec.cap()
	rec.still(100)

	heading = page.locator(".canvas[data-breakpoint='desktop'] [data-block-id]", has_text="Move gently.").last
	hx, hy = rec.center(heading.bounding_box())
	rec.move_to(hx, hy, 44)
	rec.still(8)
	rec.click(hx, hy)
	rec.hold(16)
	size = property_row(page, "Size")
	reveal(rec, size)
	rec.still(20)
	field = size.locator("input").first
	fx, fy = rec.center(field.bounding_box())
	rec.move_to(fx, fy, 44)
	rec.still(8)
	rec.click(fx, fy, click_count=3)
	rec.hold(10)
	rec.type_text("56", per_char=8)
	rec.press("Enter")
	rec.hold(30)
	rec.still(130)

	blurb = page.locator(".canvas[data-breakpoint='mobile'] [data-block-id]", has_text="Book a class").last
	bx, by = rec.center(blurb.bounding_box())
	rec.move_to(bx, by, 50)
	rec.still(8)
	rec.click(bx, by)
	rec.hold(18)
	rec.cam(1.25, (1150, 420))
	rec.still(24)
	rec.press("ArrowLeft", "←")
	rec.hold(30)
	rec.still(20)
	direction = property_row(page, "Direction")
	reveal(rec, direction)
	rec.still(20)
	vertical = direction.locator("button").nth(1)
	vx, vy = rec.center(vertical.bounding_box())
	rec.move_to(vx, vy, 50)
	rec.still(10)
	rec.click(vx, vy)
	rec.hold(30)
	rec.still(120)
	rec.cam(1.0, (720, 450))

	row = page.locator(f".canvas[data-breakpoint='desktop'] [data-block-id='{state['row']}']").first
	dx, dy = rec.center(row.bounding_box())
	rec.move_to(dx, dy, 60)
	rec.still(170)


if __name__ == "__main__":
	record("responsive-1", "styling", storyline, setup)
