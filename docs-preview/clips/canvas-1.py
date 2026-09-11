"""canvas-1: marquee over three blocks, clear, Ctrl+scroll zoom out, scroll to pan, fit to the window."""

from harness import find_page, open_page, record

CANVAS = "[data-builder-canvas]"
PILL = ".canvas-container div.fixed.bottom-12"


def setup(site):
	return find_page(site, "Bureau", "BUREAU® · Brands impossible to ignore")


def text_box(page, text):
	return page.locator(".canvas [data-block-id]", has_text=text).last.bounding_box()


def wheel(rec, total, frames, ctrl=False):
	"""Spread one scroll gesture over frames, eased, one wheel event per frame."""
	if ctrl:
		rec.pg.keyboard.down("Control")
	done = 0
	for i in range(1, frames + 1):
		t = i / frames
		e = 2 * t * t if t < 0.5 else 1 - ((-2 * t + 2) ** 2) / 2
		step = round(total * e - done, 2)
		done += step
		rec.pg.mouse.wheel(0, step)
		rec.cap()
	if ctrl:
		rec.pg.keyboard.up("Control")


def storyline(rec, name):
	page = rec.pg
	open_page(page, name)
	canvas = page.locator(CANVAS).bounding_box()
	strategy, digital = text_box(page, "Strategy"), text_box(page, "Digital")
	top, bottom = strategy["y"] - 14, digital["y"] + digital["height"] + 14
	left = canvas["x"] + 70
	right = page.locator(".canvas").first.bounding_box()
	right = right["x"] + right["width"] - 40

	rec.jump(canvas["x"] + 50, 420)
	rec.cap()
	rec.still(40)
	rec.cam(1.3, ((left + right) / 2, (top + bottom) / 2 - 40))
	rec.move_to(left, top, 40)
	rec.still(10)
	page.mouse.down()
	rec.move_to(left + 8, top + 6, 6)
	rec.move_to(right, bottom, 70)
	rec.still(24)
	page.mouse.up()
	rec.hold(12)
	rec.still(60)

	gx, gy = canvas["x"] + 60, top - 120
	rec.move_to(gx, gy, 36)
	rec.still(6)
	rec.click(gx, gy)
	rec.hold(12)
	rec.still(30)

	rec.cam(1.0, (720, 450))
	cx, cy = canvas["x"] + canvas["width"] / 2, canvas["y"] + canvas["height"] * 0.45
	rec.move_to(cx, cy, 40)
	rec.still(10)
	rec.hint("Ctrl+Scroll")
	wheel(rec, 55, 60, ctrl=True)
	rec.live(ms=400)
	rec.still(24)
	rec.hint("Scroll")
	wheel(rec, 220, 90)
	rec.live(ms=450)
	rec.still(24)

	pill = page.locator(PILL).locator("div.cursor-pointer").bounding_box()
	px, py = pill["x"] + pill["width"] / 2, pill["y"] + pill["height"] / 2
	rec.move_to(px, py, 44)
	rec.still(10)
	rec.click(px, py)
	rec.hold(20)
	rec.still(90)


if __name__ == "__main__":
	record("canvas-1", "canvas-and-blocks", storyline, setup)
