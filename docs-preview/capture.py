"""Capture documentation screenshots from the fixture site with Playwright.

One function per screenshot in docs-preview/shots/<section>.py, registered with
@shot("<section>", "<slug>-<n>"); every module under shots/ is loaded.
Frames are 1440x900 at 2x, light theme, saved as WebP under docs/<section>/images.

    /home/frappe/frappe-bench/env/bin/python docs-preview/capture.py            # all
    /home/frappe/frappe-bench/env/bin/python docs-preview/capture.py editor-tour-1 editor-tour-2
"""

import importlib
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
		if name in shots:
			raise ValueError(f"shot {name!r} is registered twice")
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


def page_name(page: Page, title, folder=None):
	"""Find a page by title; `folder` picks the copy inside a template group's folder (Fronds has none)."""
	filters = {"page_title": title, "project_folder": ["is", "not set"]}
	if folder:
		folders = page.request.get(
			f"{SITE}/api/resource/Builder Project Folder", params={"filters": json.dumps({"folder_name": folder})}
		).json()["data"]
		filters["project_folder"] = folders[0]["name"]
	result = page.request.get(
		f"{SITE}/api/resource/Builder Page", params={"filters": json.dumps(filters), "fields": json.dumps(["name"])}
	).json()["data"]
	return result[0]["name"]


def csrf_headers(page: Page):
	"""Frappe rejects a POST without the token once the session has one; the editor page exposes it."""
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=Home")
	return {"X-Frappe-CSRF-Token": page.evaluate("window.csrf_token || ''")}


def api(page: Page, method, path, **kwargs):
	"""Call /api/resource/<path> as the logged-in user; POST, PUT and DELETE carry the CSRF token."""
	if method != "get":
		kwargs["headers"] = csrf_headers(page)
	response = getattr(page.request, method)(f"{SITE}/api/resource/{path}", **kwargs)
	assert response.ok, f"{path}: {response.status} {response.text()[:200]}"
	return response.json().get("data")


def delete_scratch_script(page: Page, name):
	"""Delete a client script a scratch page carried, without touching a template group's file or record.

	duplicate_page clones keep the source's public_url, so a clone is first given its own file,
	and a script still attached to any other page is left alone."""
	def method(path, **data):
		response = page.request.post(f"{SITE}/api/method/{path}", headers=csrf_headers(page), data=data)
		assert response.ok, f"{path}: {response.status} {response.text()[:200]}"
		return response.json().get("message")

	in_use = method(
		"frappe.client.get_list",
		doctype="Builder Page Client Script",
		parent_doctype="Builder Page",
		fields=json.dumps(["parent"]),
		filters=json.dumps({"builder_script": name}),
	)
	script = method(
		"frappe.client.get_list", doctype="Builder Client Script", fields=json.dumps(["public_url"]), filters=json.dumps({"name": name})
	)
	if in_use or not script:
		return
	path = (script[0]["public_url"] or "").split("?")[0]
	shared = path and method(
		"frappe.client.get_list",
		doctype="Builder Client Script",
		filters=json.dumps({"public_url": ["like", f"{path}%"], "name": ["!=", name]}),
	)
	if shared:
		# a fresh file for the clone, so deleting it leaves the original's file alone
		method("frappe.client.set_value", doctype="Builder Client Script", name=name, fieldname=json.dumps({"public_url": ""}))
	method("frappe.client.delete", doctype="Builder Client Script", name=name)


def settle(page: Page, ms=1200):
	page.wait_for_load_state("networkidle")
	page.evaluate("document.fonts.ready")
	page.wait_for_timeout(ms)


def open_dashboard(page: Page):
	page.goto(f"{SITE}/builder")
	page.wait_for_selector("text=Home")
	settle(page)


def open_editor(page: Page, title="Home", folder=None):
	page.goto(f"{SITE}/builder/page/{page_name(page, title, folder)}")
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


def load_shots():
	# shots modules import this file as "capture", so alias the running module first
	sys.modules["capture"] = sys.modules[__name__]
	for path in sorted((Path(__file__).parent / "shots").glob("*.py")):
		if path.stem != "__init__":
			importlib.import_module(f"shots.{path.stem}")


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
	sys.path.insert(0, str(Path(__file__).parent))
	load_shots()
	sys.exit(1 if main(sys.argv[1:]) else 0)
