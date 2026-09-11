"""design-tokens-1: edit a color token in Design Tokens, the page recolors live, then the dark value in canvas dark mode.

Tokens are shared by the whole site, so the Lull copy is pointed at a scratch token
standing in for Lull's sage; the shared nav and footer components keep the real one,
so they are dropped from the copy.
"""

import json

from harness import copy_page, open_page, record

SAGE = "22bb33cc-0005-4b05-8b05-bbcc0005aa05"


def setup(site):
	name = copy_page(site, "Lull", "Lull - A slow studio", "Tokens")
	token = site.insert(
		{"doctype": "Builder Token", "token_name": "primary", "type": "Color", "value": "#71835F", "dark_value": "#93A77E"}
	)["name"]
	doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
	blocks = json.loads(doc["draft_blocks"].replace(f"var(--{SAGE}", f"var(--{token}"))
	root = blocks[0]
	root["children"] = [child for child in root["children"] if child.get("blockName") not in ("Navbar", "Footer")]
	site.set_value("Builder Page", name, draft_blocks=json.dumps(blocks))
	return {"site": site, "name": name, "token": token}


def retype(rec, value):
	rec.press("Control+a", "Ctrl+A")
	rec.hold(6)
	rec.type_text(value, per_char=3)


def run(rec, state):
	page = rec.pg
	open_page(page, state["name"])
	page.mouse.move(760, 500)
	page.mouse.wheel(-120, 0)
	page.mouse.move(470, 700)
	page.wait_for_timeout(1500)

	rec.jump(470, 700)
	rec.cap()
	rec.still(60)
	tokens = page.locator("button:has(.lucide-aperture)").first
	tx, ty = rec.center(tokens.bounding_box())
	rec.move_to(tx, ty, 40)
	rec.still(8)
	rec.click(tx, ty)
	rec.hold(24)
	rec.cam(1.2, (740, 400))
	rec.still(24)

	row = page.locator("[data-row]", has_text="primary").first
	light = row.locator("span.truncate").nth(0)
	lx, ly = rec.center(light.bounding_box())
	rec.move_to(lx, ly, 40)
	rec.still(8)
	rec.dblclick(lx, ly)
	rec.hold(10)
	retype(rec, "#C2410C")
	rec.still(10)
	rec.press("Tab")
	rec.hold(30)
	rec.still(36)
	retype(rec, "#FB923C")
	rec.still(10)
	rec.press("Enter")
	rec.live(ms=1200)
	rec.still(60)

	moon = page.locator(".lucide-moon").first
	mx, my = rec.center(moon.bounding_box())
	rec.move_to(mx, my, 50)
	rec.still(10)
	rec.click(mx, my)
	rec.live(ms=900)
	rec.still(70)
	rec.cam(1.0, (720, 450))
	rec.jump(mx, my)
	rec.still(110)


def storyline(rec, state):
	try:
		run(rec, state)
	finally:
		state["site"].delete("Builder Token", state["token"])


if __name__ == "__main__":
	record("design-tokens-1", "styling", storyline, setup)
