"""first-site-1: New, Fronds, Use template, retype the headline, Publish, the live page opens."""

import time

from harness import FOLDER, SITE, ensure_folder, record

from capture import DIALOG, settle

HEADLINE = "Plants for small apartments."


def setup(site):
	return {"site": site, "start": time.strftime("%Y-%m-%d %H:%M:%S"), "page": None}


def file_created_page(state):
	"""The template page lands at the top level; move it into Docs clips so cleanup removes it."""
	site = state["site"]
	ensure_folder(site)
	names = [state["page"]] if state["page"] else []
	names += site.names("Builder Page", page_title="Landing", project_folder=["is", "not set"], creation=[">=", state["start"]])
	for name in set(names):
		site.set_value("Builder Page", name, project_folder=FOLDER)


def run(rec, state):
	page = rec.pg
	page.goto(f"{SITE}/builder")
	page.evaluate("localStorage.setItem('displayType', 'grid'); localStorage.setItem('orderBy', 'alphabetically_z_a')")
	page.goto(f"{SITE}/builder")
	page.wait_for_selector("text=Home")
	settle(page, 3000)

	rec.jump(900, 600)
	rec.cap()
	rec.still(50)
	new = page.get_by_role("button", name="New", exact=True)
	nx, ny = rec.center(new.bounding_box())
	rec.move_to(nx, ny, 44)
	rec.still(8)
	rec.click(nx, ny)
	dialog = page.locator(DIALOG)
	fronds = dialog.get_by_text("Fronds", exact=True).first
	rec.live(until=lambda: fronds.is_visible())
	rec.live(ms=1200)
	rec.still(30)
	fx, fy = rec.center(fronds.bounding_box())
	rec.move_to(fx, fy - 60, 44)
	rec.still(8)
	rec.click(fx, fy - 60)
	card = dialog.locator("div.group", has=page.get_by_text("Landing", exact=True)).first
	rec.live(until=lambda: card.is_visible())
	rec.live(ms=1500)
	rec.still(24)
	image = card.locator("img").first
	ix, iy = rec.center(image.bounding_box())
	rec.move_to(ix, iy + 30, 44)
	rec.hold(14)
	use = card.get_by_role("button", name="Use template")
	ux, uy = rec.center(use.bounding_box())
	rec.move_to(ux, uy, 24)
	rec.still(12)
	rec.click(ux, uy)
	rec.live(until=lambda: "/builder/page/page-" in page.url, timeout=60000)
	state["page"] = page.url.rstrip("/").split("/")[-1]
	headline = page.locator(".canvas [data-block-id]", has_text="Bring something").last
	rec.live(until=lambda: headline.is_visible(), timeout=30000)
	rec.live(ms=2500)
	rec.still(30)

	hx, hy = rec.center(headline.bounding_box())
	rec.move_to(hx, hy, 44)
	rec.still(8)
	rec.dblclick(hx, hy)
	rec.hold(16)
	rec.press("Control+a", "Ctrl+A")
	rec.hold(8)
	rec.type_text(HEADLINE, per_char=3)
	rec.still(24)
	canvas = page.locator("[data-builder-canvas]").first.bounding_box()
	ox, oy = canvas["x"] + 50, canvas["y"] + canvas["height"] - 120
	rec.move_to(ox, oy, 40)
	rec.click(ox, oy)
	rec.hold(20)

	popups = []
	page.context.on("page", lambda popup: popups.append(popup))
	publish = page.get_by_role("button", name="Publish", exact=True)
	px, py = rec.center(publish.bounding_box())
	rec.move_to(px, py, 50)
	rec.still(10)
	rec.click(px, py)
	rec.live(until=lambda: bool(popups), timeout=30000)
	rec.hold(10)
	live_page = popups[-1]
	live_page.wait_for_load_state("load")
	live_page.get_by_text("Plants for small").first.wait_for()
	live_page.evaluate("document.fonts.ready")
	live_page.wait_for_timeout(800)
	rec.switch(live_page)
	rec.jump(1000, 700)
	rec.still(150)


def storyline(rec, state):
	try:
		run(rec, state)
	finally:
		file_created_page(state)


if __name__ == "__main__":
	record("first-site-1", "getting-started", storyline, setup)
