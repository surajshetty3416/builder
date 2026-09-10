"""Capture documentation screenshots from the fixture site with Playwright.

One function per screenshot, registered with @shot("<section>", "<slug>-<n>").
Frames are 1440x900 at 2x, light theme, saved as WebP under docs/<section>/images.

    /home/frappe/frappe-bench/env/bin/python docs-preview/capture.py            # all
    /home/frappe/frappe-bench/env/bin/python docs-preview/capture.py editor-tour-1 editor-tour-2
"""

import io
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", "/home/frappe/.cache/ms-playwright")

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import Page, sync_playwright

SITE = os.environ.get("DOCS_SITE", "http://docs.localhost:8000")
USER = os.environ.get("DOCS_USER", "Administrator")
PASSWORD = os.environ.get("DOCS_PASSWORD", "admin")
DOCS = Path(__file__).resolve().parent.parent / "docs"
VIEWPORT = {"width": 1440, "height": 900}
SCALE = 2
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

TOOLBAR = ".page-builder > .toolbar"
LEFT_PANEL = ".page-builder > div.left-0:not(.toolbar)"
RIGHT_PANEL = ".page-builder > div.right-0:not(.toolbar)"

shots = {}


def shot(section, name):
	def register(fn):
		shots[name] = (section, fn)
		return fn

	return register


def save(image, section, name):
	out = DOCS / section / "images" / f"{name}.webp"
	out.parent.mkdir(parents=True, exist_ok=True)
	image.save(out, "WEBP", quality=85, method=6)
	print(f"{out.relative_to(DOCS.parent)}  {image.width}x{image.height}")


def grab(page: Page, selector=None, padding=0):
	if not selector:
		return Image.open(io.BytesIO(page.screenshot()))
	box = page.locator(selector).first.bounding_box()
	clip = {
		"x": max(box["x"] - padding, 0),
		"y": max(box["y"] - padding, 0),
		"width": box["width"] + 2 * padding,
		"height": box["height"] + 2 * padding,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=clip)))


def annotate(page: Page, image, markers):
	"""Draw numbered badges at the top-left corner of each selector's element."""
	draw = ImageDraw.Draw(image)
	font = ImageFont.truetype(FONT, 15 * SCALE)
	radius = 14 * SCALE
	for number, (selector, dx, dy) in enumerate(markers, 1):
		box = page.locator(selector).first.bounding_box()
		cx, cy = (box["x"] + dx) * SCALE, (box["y"] + dy) * SCALE
		draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill="#2563eb", outline="white", width=2 * SCALE)
		draw.text((cx, cy), str(number), fill="white", font=font, anchor="mm")
	return image


def login(context):
	context.request.post(f"{SITE}/api/method/login", form={"usr": USER, "pwd": PASSWORD})


def page_name(page: Page, title):
	result = page.request.get(
		f"{SITE}/api/resource/Builder Page",
		params={"filters": json.dumps({"page_title": title}), "fields": json.dumps(["name"])},
	).json()["data"]
	return result[0]["name"]


def settle(page: Page, ms=1200):
	page.wait_for_load_state("networkidle")
	page.evaluate("document.fonts.ready")
	page.wait_for_timeout(ms)


def open_dashboard(page: Page):
	page.goto(f"{SITE}/builder")
	page.wait_for_selector("text=Home")
	settle(page)


def open_editor(page: Page, title="Home"):
	page.goto(f"{SITE}/builder/page/{page_name(page, title)}")
	page.wait_for_selector(".canvas [data-block-id]")
	settle(page, 2000)


def select_block(page: Page, text):
	page.locator(".canvas [data-block-id]", has_text=text).last.click(force=True)
	page.wait_for_timeout(500)


@shot("getting-started", "editor-tour-1")
def dashboard(page):
	open_dashboard(page)
	save(grab(page), "getting-started", "editor-tour-1")


@shot("getting-started", "editor-tour-2")
def editor_overview(page):
	open_editor(page)
	save(grab(page), "getting-started", "editor-tour-2")


@shot("getting-started", "editor-tour-3")
def properties_panel(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	save(grab(page, RIGHT_PANEL), "getting-started", "editor-tour-3")


def main(names):
	with sync_playwright() as p:
		browser = p.chromium.launch()
		context = browser.new_context(
			viewport=VIEWPORT, device_scale_factor=SCALE, color_scheme="light", timezone_id="Asia/Kolkata"
		)
		login(context)
		page = context.new_page()
		for name in names or shots:
			section, fn = shots[name]
			fn(page)
		browser.close()


if __name__ == "__main__":
	main(sys.argv[1:])
