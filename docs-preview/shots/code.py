"""Code screenshots. One @shot per frame, named <slug>-<n>.

The Fronds Home page and the site settings are used read-only. Everything else
lives in the folder "Docs code": a scratch page with two attached client
scripts, an HTML block and a component with a block client script, and a second
scratch page flagged standard. Run "code-cleanup" last to remove the pages, the
scripts, the component and the folder.
"""

import io
import json
import uuid

from PIL import Image

from capture import (
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	VIEWPORT,
	api,
	grab,
	open_editor,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "code"
FOLDER = "Docs code"
SCRIPTS_PAGE = f"{FOLDER} Scripts"
STANDARD_PAGE = f"{FOLDER} Standard"
JS_SCRIPT = "docs-code-greeting"
CSS_SCRIPT = "docs-code-theme"
COMPONENT_ID = "docs_code_year"
COMPONENT_NAME = f"{FOLDER} Year"

GREETING_JS = """document.addEventListener("DOMContentLoaded", () => {
  const hour = new Date().getHours();
  const greeting = hour < 12 ? "Good morning" : "Good evening";
  document.querySelector("[data-greeting]").textContent = greeting;
});
"""

THEME_CSS = """[data-greeting] {
  font-variant: small-caps;
  letter-spacing: 0.08em;
}
"""

YEAR_JS = """const year = this.querySelector(".year");
year.textContent = new Date().getFullYear();
"""

YEAR_CSS = """.year {
  font-variant-numeric: tabular-nums;
}
"""

EMBED_HTML = """<iframe
  width="560"
  height="315"
  src="https://www.youtube.com/embed/aqz-KE-bpKQ"
  title="Big Buck Bunny"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen></iframe>"""


def block_id():
	return uuid.uuid4().hex[:8]


def text(element, html, name, **styles):
	return {"element": element, "blockId": block_id(), "blockName": name, "innerHTML": html, "baseStyles": styles}


def root(children):
	styles = {
		"display": "flex",
		"flexDirection": "column",
		"alignItems": "center",
		"paddingTop": "64px",
		"paddingBottom": "64px",
		"gap": "24px",
		"fontFamily": "Inter",
	}
	return {"element": "div", "originalElement": "body", "blockId": "root", "baseStyles": styles, "children": children}


def scripts_blocks():
	greeting = text("p", "Good morning", "Greeting", fontSize="18px", color="#6b7280")
	greeting["attributes"] = {"data-greeting": ""}
	embed = {
		"element": "div",
		"originalElement": "__raw_html__",
		"blockId": block_id(),
		"blockName": "Embed HTML",
		"innerHTML": EMBED_HTML,
		"baseStyles": {"height": "fit-content", "width": "fit-content"},
	}
	return [
		root(
			[
				text("h1", "Scripts on a page", "Heading", fontSize="40px", fontWeight="700"),
				greeting,
				embed,
			]
		)
	]


def year_definition():
	return {
		"element": "div",
		"blockId": "year_root",
		"blockName": "Copyright line",
		"baseStyles": {"display": "flex", "flexDirection": "row", "gap": "6px", "fontSize": "14px", "color": "#6b7280"},
		"clientScript": {"js": YEAR_JS, "css": YEAR_CSS},
		"children": [
			text("span", "Copyright", "Label"),
			{"element": "span", "blockId": "year_value", "blockName": "Year", "classes": ["year"], "innerHTML": "2024"},
			text("span", "Fronds", "Brand"),
		],
	}


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def ensure_script(page, name, script_type, script):
	if api(page, "get", "Builder Client Script", params={"filters": json.dumps({"name": name})}):
		return
	api(page, "post", "Builder Client Script", data={"name": name, "script_type": script_type, "script": script})


def scratch_page(page, title, route, blocks, **fields):
	ensure_folder(page)
	existing = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": title})})
	if existing:
		return existing[0]["name"]
	doc = {
		"page_title": title,
		"project_folder": FOLDER,
		"route": route,
		"blocks": json.dumps(blocks),
		"draft_blocks": json.dumps(blocks),
		**fields,
	}
	return api(page, "post", "Builder Page", data=doc)["name"]


def ensure_component(page, for_page):
	if api(page, "get", "Builder Component", params={"filters": json.dumps({"name": COMPONENT_ID})}):
		return
	api(
		page,
		"post",
		"Builder Component",
		data={
			"component_id": COMPONENT_ID,
			"component_name": COMPONENT_NAME,
			"block": json.dumps(year_definition()),
			"for_web_page": for_page,
		},
	)


def setup(page):
	ensure_script(page, JS_SCRIPT, "JavaScript", GREETING_JS)
	ensure_script(page, CSS_SCRIPT, "CSS", THEME_CSS)
	scripts_page = scratch_page(
		page,
		SCRIPTS_PAGE,
		"docs-code-scripts",
		scripts_blocks(),
		client_scripts=[{"builder_script": JS_SCRIPT}, {"builder_script": CSS_SCRIPT}],
	)
	ensure_component(page, scripts_page)
	scratch_page(page, STANDARD_PAGE, "docs-code-standard", [root([text("h1", "Shipped with the app", "Heading")])], is_standard=1)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def open_settings(page, label, index=-1):
	"""The dialog reopens on the last tab used, so always pick one; index 0 is the Current Page entry."""
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1000)
	page.locator(DIALOG).get_by_role("button", name=label, exact=True).nth(index).click()
	settle(page, 1200)


def open_client_script_dialog(page):
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name="Client Script", exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 2000)


def clip_around(page, x, y, width, height):
	clip = {
		"x": max(min(x, VIEWPORT["width"] - width), 0),
		"y": max(min(y, VIEWPORT["height"] - height), 0),
		"width": width,
		"height": height,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=clip)))


# Page scripts and styles


@shot(SECTION, "page-scripts-1")
def code_tab(page):
	open_editor(page)
	open_tab(page, 3)
	save(grab(page, LEFT_PANEL, height=420), SECTION, "page-scripts-1")


@shot(SECTION, "page-scripts-2")
def client_script_dialog(page):
	setup(page)
	open_editor(page, SCRIPTS_PAGE)
	open_client_script_dialog(page)
	save(grab(page, DIALOG), SECTION, "page-scripts-2")
	page.keyboard.press("Escape")


@shot(SECTION, "page-scripts-3")
def block_client_script_dialog(page):
	setup(page)
	open_editor(page, SCRIPTS_PAGE)
	open_tab(page, 2)
	page.locator(LEFT_PANEL).get_by_text(COMPONENT_NAME, exact=True).first.dblclick()
	page.wait_for_selector("text=Save Component")
	settle(page, 2500)
	open_client_script_dialog(page)
	save(grab(page, DIALOG), SECTION, "page-scripts-3")
	page.keyboard.press("Escape")


# Global scripts and styles


@shot(SECTION, "global-scripts-1")
def global_code(page):
	open_editor(page)
	open_settings(page, "Code")
	label = page.locator(DIALOG).get_by_text("Client Script", exact=True).first
	label.evaluate("el => el.scrollIntoView({block: 'start'})")
	settle(page, 600)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Client Script", height=660), SECTION, "global-scripts-1")
	page.keyboard.press("Escape")


# HTML blocks and embeds


@shot(SECTION, "html-and-embeds-1")
def html_dialog(page):
	setup(page)
	open_editor(page, SCRIPTS_PAGE)
	page.locator(".canvas [data-block-id]", has=page.locator("iframe")).last.dblclick(force=True)
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	save(grab(page, DIALOG), SECTION, "html-and-embeds-1")
	page.keyboard.press("Escape")


@shot(SECTION, "html-and-embeds-2")
def html_options(page):
	setup(page)
	open_editor(page, SCRIPTS_PAGE)
	open_tab(page, 1)
	page.locator(LEFT_PANEL).locator(".layer-label", has_text="Embed HTML").first.click()
	settle(page, 800)
	page.locator(RIGHT_PANEL).get_by_text("HTML Options", exact=True).first.scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="HTML Options", height=170), SECTION, "html-and-embeds-2")


# External editor


@shot(SECTION, "external-editor-1")
def api_access(page):
	page.goto(f"{SITE}/app/user/Administrator")
	page.wait_for_selector(".form-section", timeout=60000)
	settle(page, 2500)
	# API Access sits on the form's Settings tab, which is not the one the form opens on
	page.locator(".form-tabs button.nav-link", has_text="Settings").first.click()
	heading = page.locator(".section-head", has_text="API Access").first
	heading.wait_for()
	heading.scroll_into_view_if_needed()
	# the section is collapsed until its head is clicked
	heading.click()
	settle(page, 1000)
	heading.scroll_into_view_if_needed()
	settle(page, 500)
	box = heading.bounding_box()
	save(clip_around(page, box["x"] - 24, box["y"] - 24, 900, 180), SECTION, "external-editor-1")


# Standard pages


@shot(SECTION, "standard-pages-1")
def standard_page_switch(page):
	setup(page)
	open_editor(page, STANDARD_PAGE)
	open_settings(page, "General", 0)
	page.locator(DIALOG).get_by_text("Standard Page", exact=True).scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Standard Page", height=200), SECTION, "standard-pages-1")
	page.keyboard.press("Escape")


# Developer settings


@shot(SECTION, "developer-settings-1")
def developer_settings(page):
	open_editor(page)
	open_settings(page, "Developer")
	save(grab(page, DIALOG), SECTION, "developer-settings-1")
	page.keyboard.press("Escape")


@shot(SECTION, "code-cleanup")
def cleanup(page):
	"""Delete the scratch component, pages, scripts and folder. Run last."""
	# the component links the page through for_web_page, so it has to go first
	if api(page, "get", "Builder Component", params={"filters": json.dumps({"name": COMPONENT_ID})}):
		api(page, "delete", f"Builder Component/{COMPONENT_ID}")
	pages = api(page, "get", "Builder Page", params={"filters": json.dumps({"project_folder": FOLDER})})
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	for name in (JS_SCRIPT, CSS_SCRIPT):
		if api(page, "get", "Builder Client Script", params={"filters": json.dumps({"name": name})}):
			api(page, "delete", f"Builder Client Script/{name}")
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	for doc in folders:
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
