"""preview-and-publish-1: edit a paragraph, Publish Changes, the arrow menu, the live page."""

from harness import copy_page, open_page, record

NEW_TEXT = "New essays every other Sunday."


def setup(site):
	name = copy_page(site, "Quill", "Quill - Latest", "Publish")
	site.run("Builder Page", name, "publish")
	return name


def zoom_canvas(rec, anchor, steps):
	x, y = rec.center(anchor)
	rec.pg.mouse.move(x, y)
	rec.pg.keyboard.down("Control")
	for _ in range(steps):
		rec.pg.mouse.wheel(0, -20)
		rec.pg.wait_for_timeout(40)
	rec.pg.keyboard.up("Control")
	rec.pg.wait_for_timeout(800)


def storyline(rec, name):
	page = rec.pg
	open_page(page, name)
	paragraph = page.locator(".canvas [data-block-id]", has_text="Essays, notes").last
	zoom_canvas(rec, paragraph.bounding_box(), 6)
	button = page.get_by_role("button", name="Publish", exact=True)

	rec.jump(1000, 620)
	rec.cap()
	rec.still(50)
	px, py = rec.center(paragraph.bounding_box())
	rec.move_to(px, py, 42)
	rec.still(8)
	rec.dblclick(px, py)
	rec.hold(18)
	rec.press("Control+a", "Ctrl+A")
	rec.hold(14)
	rec.type_text(NEW_TEXT, per_char=3)
	rec.still(24)

	rec.press("Escape")
	rec.live(until=lambda: page.get_by_role("button", name="Publish Changes").is_visible())
	rec.cam(1.3, (1180, 200))
	rec.hold(12)
	publish = page.get_by_role("button", name="Publish Changes")
	bx, by = rec.center(publish.bounding_box())
	rec.move_to(bx, by, 48)
	rec.still(30)

	popups = []
	page.context.on("page", lambda popup: popups.append(popup))
	rec.click(bx, by)
	rec.hold(6)
	rec.live(until=lambda: popups and not publish.is_visible() and button.is_visible())
	rec.still(30)

	chevron = page.locator(".page-builder > .toolbar button:has(.lucide-chevron-down)").last
	cx, cy = rec.center(chevron.bounding_box())
	rec.move_to(cx, cy, 30)
	rec.still(6)
	rec.click(cx, cy)
	rec.hold(18)
	rec.still(100)
	rec.press("Escape")
	rec.hold(12)
	rec.cam(1.0, (720, 450))

	link = page.locator(".lucide-external-link").first
	lx, ly = rec.center(link.bounding_box())
	rec.move_to(lx, ly, 46)
	rec.still(8)
	rec.click(lx, ly)
	rec.hold(10)
	live_page = popups[-1]
	live_page.wait_for_load_state("load")
	live_page.get_by_text(NEW_TEXT).wait_for()
	live_page.evaluate("document.fonts.ready")
	live_page.wait_for_timeout(600)
	rec.switch(live_page)
	rec.jump(1000, 620)
	rec.still(165)


if __name__ == "__main__":
	record("preview-and-publish-1", "pages-and-publishing", storyline, setup)
