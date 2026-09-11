"""Code screenshots. One @shot per frame, named <slug>-<n>.

Frames are shot on the Vitae template group; its pages and the site settings are
used read-only. Frames that need state copy Vitae pages into the folder
"Docs reshoot code" on first use: the CV with a print button, two page scripts
and a component with a block client script, the Contact page with a map embed,
and the Engagements page flagged standard. Run "code-cleanup" last to remove the
pages, the scripts the copies cloned, the component and the folder.
"""

import copy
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
	grab,
	open_editor,
	save,
	settle,
	shot,
)

SECTION = "code"
GROUP = "Vitae"
FOLDER = "Docs reshoot code"
VITAE_CV = "Adrien Vale · Fractional CFO"
CV_PAGE = "Docs code CV"
CONTACT_PAGE = "Docs code Contact"
STANDARD_PAGE = "Docs code Standard"
JS_SCRIPT = "docs-code-print"
CSS_SCRIPT = "docs-code-print-style"
COMPONENT_ID = "docs_code_revised"
COMPONENT_NAME = "Docs code Revised"

PRINT_JS = """const button = document.querySelector("[data-print]");
button.addEventListener("click", () => window.print());
"""

PRINT_CSS = """@media print {
  [data-print] {
    display: none;
  }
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
  width="100%"
  height="100%"
  src="https://www.openstreetmap.org/export/embed.html?bbox=8.52,47.365,8.56,47.385&layer=mapnik&marker=47.3769,8.5417"
  title="Office in Zurich"
  style="border: 0"></iframe>"""


def csrf_token(page):
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=All Pages")
	return page.evaluate("window.csrf_token")


def call(page, endpoint, **kwargs):
	headers = {"X-Frappe-CSRF-Token": csrf_token(page)}
	response = page.request.post(f"{SITE}/api/method/{endpoint}", data=kwargs, headers=headers)
	body = response.json()
	if not response.ok:
		raise RuntimeError(body.get("exception") or body)
	return body.get("message")


def names(page, doctype, **filters):
	rows = call(page, "frappe.client.get_list", doctype=doctype, filters=filters, limit_page_length=100)
	return [row["name"] for row in rows]


def insert(page, doc):
	return call(page, "frappe.client.insert", doc=json.dumps(doc))["name"]


def block_id():
	return uuid.uuid4().hex[:10]


def find(blocks, block_name):
	for block in blocks:
		if block.get("blockName") == block_name:
			return block
		found = find(block.get("children") or [], block_name)
		if found:
			return found


def scratch_page(page, title, source, edit=None, **fields):
	"""Copy a Vitae page into the scratch folder as `title`, change its blocks with `edit`; reused if it exists."""
	found = names(page, "Builder Page", page_title=title)
	if found:
		return found[0]
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		insert(page, {"doctype": "Builder Project Folder", "folder_name": FOLDER})
	source_name = names(page, "Builder Page", page_title=source, project_folder=GROUP)[0]
	doc = call(page, "builder.api.duplicate_page", page_name=source_name)
	# a cloned script keeps the source's file, so deleting the clone later would delete the Vitae page's file
	for row in doc["client_scripts"]:
		call(page, "frappe.client.set_value", doctype="Builder Client Script", name=row["builder_script"], fieldname={"public_url": ""})
	blocks = json.loads(doc.get("draft_blocks") or doc["blocks"])
	if edit:
		edit(blocks)
	values = {"page_title": title, "project_folder": FOLDER, "blocks": json.dumps(blocks), "draft_blocks": json.dumps(blocks)}
	call(page, "frappe.client.set_value", doctype="Builder Page", name=doc["name"], fieldname={**values, **fields})
	return doc["name"]


def add_print_button(blocks):
	sheet = find(blocks, "CV Sheet")
	label = find(blocks, "Sheet Section · Toolkit")
	button = copy.deepcopy(label)
	button.update(element="button", blockId=block_id(), blockName="Print CV", innerHTML="Print or save as PDF")
	button["customAttributes"] = {"data-print": ""}
	button["baseStyles"].update(marginTop="32px", cursor="pointer")
	sheet["children"].insert(len(sheet["children"]) - 1, button)


def add_map(blocks):
	sheet = find(blocks, "Contact Sheet")
	label = copy.deepcopy(find(blocks, "Sheet Section · Write"))
	label.update(blockId=block_id(), blockName="Sheet Section · Office", innerHTML="Office")
	embed = {
		"element": "div",
		"originalElement": "__raw_html__",
		"blockId": block_id(),
		"blockName": "Embed HTML",
		"innerHTML": EMBED_HTML,
		"baseStyles": {"width": "100%", "height": "280px", "marginTop": "16px"},
	}
	sheet["children"][-1:-1] = [label, embed]


def ensure_script(page, name, script_type, script):
	if not names(page, "Builder Client Script", name=name):
		insert(page, {"doctype": "Builder Client Script", "name": name, "script_type": script_type, "script": script})


def revised_definition():
	styles = {"fontFamily": "IBM Plex Sans", "fontSize": "10px", "fontWeight": "600", "letterSpacing": "0.14em"}
	return {
		"element": "div",
		"blockId": "revised_root",
		"blockName": "CV revised",
		"baseStyles": {"display": "flex", "flexDirection": "row", "gap": "6px", "color": "#8A8781", **styles},
		"clientScript": {"js": YEAR_JS, "css": YEAR_CSS},
		"children": [
			{"element": "span", "blockId": "revised_label", "blockName": "Label", "innerHTML": "CV revised"},
			{"element": "span", "blockId": "revised_year", "blockName": "Year", "classes": ["year"], "innerHTML": "2024"},
		],
	}


def setup_cv(page):
	cv_page = scratch_page(page, CV_PAGE, VITAE_CV, add_print_button)
	doc = call(page, "frappe.client.get", doctype="Builder Page", name=cv_page)
	attached = [row["builder_script"] for row in doc["client_scripts"]]
	if JS_SCRIPT not in attached:
		ensure_script(page, JS_SCRIPT, "JavaScript", PRINT_JS)
		ensure_script(page, CSS_SCRIPT, "CSS", PRINT_CSS)
		rows = [{"builder_script": name} for name in attached + [JS_SCRIPT, CSS_SCRIPT]]
		call(page, "frappe.client.set_value", doctype="Builder Page", name=cv_page, fieldname={"client_scripts": rows})
	if not names(page, "Builder Component", name=COMPONENT_ID):
		component = {
			"doctype": "Builder Component",
			"component_id": COMPONENT_ID,
			"component_name": COMPONENT_NAME,
			"block": json.dumps(revised_definition()),
			"for_web_page": cv_page,
		}
		insert(page, component)
	return cv_page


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
	setup_cv(page)
	open_editor(page, CV_PAGE, folder=FOLDER)
	open_tab(page, 3)
	save(grab(page, LEFT_PANEL, height=420), SECTION, "page-scripts-1")


@shot(SECTION, "page-scripts-2")
def client_script_dialog(page):
	setup_cv(page)
	open_editor(page, CV_PAGE, folder=FOLDER)
	open_client_script_dialog(page)
	page.locator(DIALOG).get_by_text(JS_SCRIPT, exact=True).first.click()
	settle(page, 1200)
	save(grab(page, DIALOG), SECTION, "page-scripts-2")
	page.keyboard.press("Escape")


@shot(SECTION, "page-scripts-3")
def block_client_script_dialog(page):
	setup_cv(page)
	open_editor(page, CV_PAGE, folder=FOLDER)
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
	open_editor(page, VITAE_CV, folder=GROUP)
	open_settings(page, "Code")
	label = page.locator(DIALOG).get_by_text("Client Script", exact=True).first
	label.evaluate("el => el.scrollIntoView({block: 'start'})")
	settle(page, 600)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Client Script", height=660), SECTION, "global-scripts-1")
	page.keyboard.press("Escape")


# HTML blocks and embeds


def open_contact(page):
	scratch_page(page, CONTACT_PAGE, "Contact · Adrien Vale", add_map)
	open_editor(page, CONTACT_PAGE, folder=FOLDER)


@shot(SECTION, "html-and-embeds-1")
def html_dialog(page):
	open_contact(page)
	page.locator(".canvas [data-block-id]", has=page.locator("iframe")).last.dblclick(force=True)
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	save(grab(page, DIALOG), SECTION, "html-and-embeds-1")
	page.keyboard.press("Escape")


@shot(SECTION, "html-and-embeds-2")
def html_options(page):
	open_contact(page)
	# the embed sits two levels down in Layers, collapsed on load, so select it on the canvas
	page.locator(".canvas [data-block-id]", has=page.locator("iframe")).last.click(force=True)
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
	# no app is set, so developer mode on this site does not export the copy anywhere
	scratch_page(page, STANDARD_PAGE, "Engagements · Adrien Vale", is_standard=1)
	open_editor(page, STANDARD_PAGE, folder=FOLDER)
	open_settings(page, "General", 0)
	page.locator(DIALOG).get_by_text("Standard Page", exact=True).scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, f"{DIALOG} div.flex-1", from_text="Standard Page", height=200), SECTION, "standard-pages-1")
	page.keyboard.press("Escape")


# Developer settings


@shot(SECTION, "developer-settings-1")
def developer_settings(page):
	open_editor(page, VITAE_CV, folder=GROUP)
	open_settings(page, "Developer")
	save(grab(page, DIALOG), SECTION, "developer-settings-1")
	page.keyboard.press("Escape")


@shot(SECTION, "code-cleanup")
def cleanup(page):
	"""Delete the scratch component, pages, their scripts and the folder. Run last."""
	# the component links the CV copy through for_web_page, so it has to go first
	if names(page, "Builder Component", name=COMPONENT_ID):
		call(page, "frappe.client.delete", doctype="Builder Component", name=COMPONENT_ID)
	pages = names(page, "Builder Page", project_folder=FOLDER)
	for name in pages:
		doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
		call(page, "frappe.client.delete", doctype="Builder Page", name=name)
		# duplicate_page clones the page's client scripts, and deleting the page leaves them behind;
		# scratch_page gave each clone its own file, so this does not touch the Vitae files
		for row in doc["client_scripts"]:
			if names(page, "Builder Client Script", name=row["builder_script"]):
				call(page, "frappe.client.delete", doctype="Builder Client Script", name=row["builder_script"])
	if names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "builder.api.delete_folder", folder_name=FOLDER)
	print(f"deleted {len(pages)} scratch pages")
