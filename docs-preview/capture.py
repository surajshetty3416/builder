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
BREAKPOINT_BAR = r".canvas-container div.top-\[-60px\]"
DIALOG = "[role='dialog']"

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


def grab(page: Page, selector=None, padding=0, height=None, from_text=None):
	"""Crop to an element. `from_text` starts the crop at a label inside it, `height` caps it."""
	if not selector:
		return Image.open(io.BytesIO(page.screenshot()))
	box = page.locator(selector).first.bounding_box()
	top = box["y"]
	if from_text:
		top = page.locator(selector).get_by_text(from_text, exact=True).first.bounding_box()["y"] - 12
	clip = {
		"x": max(box["x"] - padding, 0),
		"y": max(top - padding, 0),
		"width": box["width"] + 2 * padding,
		"height": min(height or box["height"], box["y"] + box["height"] - top) + 2 * padding,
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


def open_templates(page: Page):
	open_dashboard(page)
	page.get_by_role("button", name="New", exact=True).click()
	page.wait_for_selector(DIALOG)
	back = page.get_by_role("button", name="Back to all templates")
	if back.count():
		back.click()
	page.wait_for_selector("text=Start from scratch")
	settle(page, 2500)


def open_template_group(page: Page, name="Fronds"):
	open_templates(page)
	page.locator(DIALOG).get_by_text(name, exact=True).first.click()
	page.wait_for_selector("text=Use all")
	settle(page, 1500)


def show_only_breakpoint(page: Page, index):
	page.locator(BREAKPOINT_BAR).locator("span").nth(index).click(modifiers=["ControlOrMeta"])
	settle(page, 1500)


@shot("getting-started", "install-1")
def desk(page):
	page.goto(f"{SITE}/app")
	settle(page, 2500)
	save(grab(page), "getting-started", "install-1")


@shot("getting-started", "editor-tour-1")
def dashboard(page):
	open_dashboard(page)
	save(grab(page), "getting-started", "editor-tour-1")


@shot("getting-started", "editor-tour-2")
def editor_annotated(page):
	open_editor(page)
	markers = [
		(f"{TOOLBAR} .left-3", 60, 18),
		(f"{TOOLBAR} > div:nth-child(2)", -22, 18),
		(f"{TOOLBAR} .right-3", -14, 18),
		(LEFT_PANEL, 28, 18),
		(".canvas", 12, 12),
		(RIGHT_PANEL, 18, 24),
	]
	save(annotate(page, grab(page), markers), "getting-started", "editor-tour-2")


@shot("getting-started", "editor-tour-3")
def toolbar(page):
	open_editor(page)
	save(grab(page, TOOLBAR), "getting-started", "editor-tour-3")


@shot("getting-started", "editor-tour-4")
def insert_panel(page):
	open_editor(page)
	page.locator(LEFT_PANEL).locator("button").first.click()
	settle(page, 1000)
	save(grab(page, LEFT_PANEL, height=640), "getting-started", "editor-tour-4")


@shot("getting-started", "editor-tour-5")
def properties_panel(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	save(grab(page, RIGHT_PANEL, height=640), "getting-started", "editor-tour-5")


@shot("getting-started", "editor-tour-6")
def settings_dialog(page):
	open_editor(page)
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	save(grab(page, DIALOG), "getting-started", "editor-tour-6")


@shot("getting-started", "templates-1")
def template_gallery(page):
	open_templates(page)
	save(grab(page, DIALOG), "getting-started", "templates-1")


@shot("getting-started", "templates-2")
def template_group(page):
	open_template_group(page)
	save(grab(page, DIALOG), "getting-started", "templates-2")


@shot("getting-started", "templates-3")
def template_preview(page):
	open_template_group(page)
	page.locator(DIALOG).get_by_text("Landing", exact=True).hover()
	page.get_by_role("button", name="Preview").first.click()
	settle(page, 2500)
	save(grab(page, DIALOG), "getting-started", "templates-3")


@shot("getting-started", "first-site-2")
def edit_text(page):
	open_editor(page)
	page.locator(".canvas [data-block-id]", has_text="Bring something").last.dblclick(force=True)
	settle(page, 800)
	save(grab(page), "getting-started", "first-site-2")


@shot("getting-started", "first-site-3")
def image_options(page):
	open_editor(page)
	page.locator(".canvas img").first.click(force=True)
	settle(page, 800)
	save(grab(page, RIGHT_PANEL, from_text="Image Options", height=185), "getting-started", "first-site-3")


@shot("getting-started", "first-site-4")
def button_style(page):
	open_editor(page)
	select_block(page, "Browse the collection")
	page.locator(RIGHT_PANEL).get_by_text("Style", exact=True).first.evaluate("el => el.scrollIntoView({block: 'start'})")
	page.locator(RIGHT_PANEL).evaluate("el => el.scrollBy(0, -64)")
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Style", height=380), "getting-started", "first-site-4")


@shot("getting-started", "first-site-5")
def mobile_breakpoint(page):
	open_editor(page)
	show_only_breakpoint(page, -1)
	save(grab(page), "getting-started", "first-site-5")


@shot("getting-started", "first-site-6")
def publish_menu(page):
	open_editor(page)
	page.locator(TOOLBAR).locator("button").last.click()
	settle(page, 800)
	clip = {"x": VIEWPORT["width"] - 460, "y": 0, "width": 460, "height": 220}
	save(Image.open(io.BytesIO(page.screenshot(clip=clip))), "getting-started", "first-site-6")


def main(names):
	with sync_playwright() as p:
		browser = p.chromium.launch()
		context = browser.new_context(
			viewport=VIEWPORT, device_scale_factor=SCALE, color_scheme="light", timezone_id="Asia/Kolkata"
		)
		login(context)
		page = context.new_page()
		failed = []
		for name in names or shots:
			section, fn = shots[name]
			try:
				fn(page)
			except Exception as error:
				failed.append(name)
				print(f"{name}: {type(error).__name__}: {str(error).splitlines()[0]}")
		browser.close()
	return failed


if __name__ == "__main__":
	sys.exit(1 if main(sys.argv[1:]) else 0)
