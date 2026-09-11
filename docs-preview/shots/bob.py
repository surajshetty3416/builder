"""Bob screenshots. One @shot per frame, named <slug>-<n>.

The fixture site has no AI provider and no key, so the setup frames show the real
state. The chat frames need Bob switched on: they answer the two setup lookups
(ai_setup_state, get_ai_models) inside the browser with a stand-in provider that
never reaches the site, and read real Builder AI Session and Builder AI Message
records seeded on scratch pages in the folder "Docs bob". Run "bob-cleanup" last.
"""

import io
import json
import subprocess

from PIL import Image

from capture import DIALOG, LEFT_PANEL, SITE, api, grab, open_editor, save, select_block, settle, shot

SECTION = "bob"
FOLDER = "Docs bob"
STUDIO = "Docs bob studio"
BLANK = "Docs bob blank"
STREAM = "Docs bob stream"
MODEL = "openrouter/anthropic/claude-sonnet-5"
SETUP_STATE = "**/api/method/builder.ai.api.ai_setup_state"
MODELS_LIST = "**/api/method/builder.ai.api.get_ai_models"
VERIFY_KEY = "**/api/method/builder.ai.api.verify_ai_key"

BUILD_PROMPT = (
	"Build a landing page for Stillpoint, a boutique yoga studio in Indiranagar. Calm, airy, minimal with "
	"soft natural tones. Sections: a hero, the class schedule, the teachers, membership pricing, and a "
	"book-a-first-class button."
)
EDIT_PROMPT = "Make the hero headline bigger and move the schedule above the teachers."
FORM_PROMPT = "Make the booking form actually save entries."

BUILD_REPLY = (
	"Built the page around a split layout: a full-height studio photo on the left, the schedule and pricing "
	"stacked on the right. Next I'd wire the booking button to a real form so signups are saved."
)
EDIT_REPLY = "Bumped the headline to 72px and moved the schedule up: it's what fills classes."


def text(element, html, name, block_id, **styles):
	return {"element": element, "blockId": block_id, "blockName": name, "innerHTML": html, "baseStyles": styles}


def section(name, block_id, children, **styles):
	base = {"display": "flex", "flexDirection": "column", "gap": "16px", "width": "100%", "maxWidth": "960px"}
	return {"element": "section", "blockId": block_id, "blockName": name, "baseStyles": {**base, **styles}, "children": children}


def row(label, time, block_id):
	styles = {"display": "flex", "justifyContent": "space-between", "borderBottom": "1px solid rgba(0,0,0,0.12)", "paddingBottom": "12px"}
	return {
		"element": "div",
		"blockId": block_id,
		"blockName": f"Row {label}",
		"baseStyles": styles,
		"children": [text("span", label, "Class", f"{block_id}a"), text("span", time, "Time", f"{block_id}b", color="#6b6b6b")],
	}


def field(placeholder, block_id):
	styles = {"border": "1px solid rgba(0,0,0,0.2)", "padding": "12px", "borderRadius": "6px", "width": "100%"}
	return {"element": "input", "blockId": block_id, "blockName": placeholder, "attributes": {"placeholder": placeholder}, "baseStyles": styles}


def studio_blocks():
	hero = section(
		"Hero",
		"bobhero0001",
		[
			text("h1", "Stillpoint", "Hero heading", "bobhead0001", fontSize="56px", fontWeight="600", letterSpacing="-0.02em"),
			text("p", "Slow yoga in a quiet Indiranagar courtyard.", "Hero lead", "boblead0001", fontSize="20px", color="#5b5b56", maxWidth="48ch"),
			text("a", "Book a first class", "Book button", "bobbtn00001", backgroundColor="#3E5C4B", color="#ffffff", padding="14px 28px", borderRadius="100px", fontWeight="500", width="fit-content"),
		],
		paddingTop="96px",
		paddingBottom="64px",
	)
	schedule = section(
		"Schedule",
		"bobsched001",
		[
			text("h2", "This week", "Schedule heading", "bobschh0001", fontSize="32px", fontWeight="600"),
			row("Morning flow", "Mon, Wed, Fri, 7:00", "bobrow00001"),
			row("Slow yin", "Tue, Thu, 19:00", "bobrow00002"),
			row("Beginners", "Sat, 9:30", "bobrow00003"),
		],
	)
	teachers = section(
		"Teachers",
		"bobteach001",
		[
			text("h2", "Teachers", "Teachers heading", "bobteah0001", fontSize="32px", fontWeight="600"),
			text("p", "Priya and Arjun have taught together since 2019.", "Teachers copy", "bobteap0001", color="#5b5b56"),
		],
	)
	form = section(
		"Booking form",
		"bobform0001",
		[
			text("h2", "Book a first class", "Form heading", "bobformh001", fontSize="32px", fontWeight="600"),
			field("Name", "bobfld00001"),
			field("Email", "bobfld00002"),
			field("Preferred class", "bobfld00003"),
			text("button", "Send", "Send button", "bobsend0001", backgroundColor="#3E5C4B", color="#ffffff", padding="12px 24px", borderRadius="6px", width="fit-content"),
		],
		paddingBottom="96px",
	)
	form["classes"] = ["booking-form"]
	return [root([hero, schedule, teachers, form])]


def root(children):
	styles = {
		"display": "flex",
		"flexDirection": "column",
		"alignItems": "center",
		"gap": "48px",
		"paddingLeft": "40px",
		"paddingRight": "40px",
		"backgroundColor": "#F4F1EA",
		"color": "#1f2a24",
		"fontFamily": "Inter",
		"minHeight": "100vh",
	}
	return {"element": "div", "originalElement": "body", "blockId": "root", "baseStyles": styles, "children": children}


# --- fixture state ---------------------------------------------------------


def ensure_folder(page):
	if not api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})}):
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def ensure_page(page, title, route, blocks):
	ensure_folder(page)
	existing = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": title})})
	if existing:
		return existing[0]["name"]
	doc = {"page_title": title, "project_folder": FOLDER, "route": route, "blocks": json.dumps(blocks), "draft_blocks": json.dumps(blocks)}
	return api(page, "post", "Builder Page", data=doc)["name"]


def step(step_id, kind, ms, **fields):
	return {"id": step_id, "kind": kind, "status": "done", "ms": ms, **fields}


def message(page, session, role, content, status="", metadata=None):
	api(
		page,
		"post",
		"Builder AI Message",
		data={
			"session": session,
			"role": role,
			"message_type": "chat",
			"task_type": "agent",
			"status": status,
			"content": content,
			"metadata_json": json.dumps(metadata) if metadata else "",
		},
	)


def session(page, page_name, when):
	doc = {"page": page_name, "session_user": "Administrator", "status": "Active", "selected_model": MODEL, "last_interaction_on": when}
	return api(page, "post", "Builder AI Session", data=doc)["name"]


def seed_sessions(page, page_name):
	if api(page, "get", "Builder AI Session", params={"filters": json.dumps({"page": page_name})}):
		return
	build = session(page, page_name, "2026-09-10 10:05:00")
	message(page, build, "user", BUILD_PROMPT)
	message(
		page,
		build,
		"assistant",
		BUILD_REPLY,
		status="complete",
		metadata={
			"steps": [
				step(0, "thinking", 4200),
				step(1, "tool", 900, tool="query_records", summary="Read the pages"),
				step(2, "tool", 600, tool="set_design_token", summary="Set token: stillpoint-ink"),
				step(3, "tool", 500, tool="set_design_token", summary="Set token: stillpoint-sage"),
				step(4, "tool", 2100, tool="search_images", summary="Searched for photos"),
				step(5, "tool", 38000, tool="generate_page", summary="Built the page"),
				step(6, "tool", 6400, tool="preview_page", summary="Checked how it looks"),
			],
			"revertSnapshot": "docs-bob-before-build",
			"debug": {"elapsedMs": 61000},
		},
	)
	message(page, build, "user", EDIT_PROMPT, metadata={"selectedBlockContext": [{"id": "bobhead0001", "label": "Hero heading"}]})
	message(
		page,
		build,
		"assistant",
		EDIT_REPLY,
		status="complete",
		metadata={
			"steps": [
				step(0, "thinking", 2600),
				step(1, "tool", 300, tool="read_block", summary="Read block: Hero heading"),
				step(2, "tool", 400, tool="update_block", summary="Update block"),
				step(3, "tool", 300, tool="move_block", summary="Move block"),
			],
			"affectedBlocks": [
				{"block_id": "bobhead0001", "blockName": "Hero heading", "element": "h1", "changedProps": ["fontSize"]},
				{"block_id": "bobsched001", "blockName": "Schedule", "element": "section", "changedProps": ["moved"]},
			],
			"revertSnapshot": "docs-bob-before-edit",
			"debug": {"elapsedMs": 14000},
		},
	)
	form = session(page, page_name, "2026-09-10 09:40:00")
	message(page, form, "user", FORM_PROMPT)
	message(
		page,
		form,
		"assistant",
		"Save this form's submissions as 'Booking Request' records?",
		status="pending_action",
		metadata={
			"kind": "connect_form",
			"payload": {
				"doctype_name": "Booking Request",
				"fields": [
					{"fieldname": "full_name", "label": "Name", "fieldtype": "Data"},
					{"fieldname": "email", "label": "Email", "fieldtype": "Data"},
					{"fieldname": "preferred_class", "label": "Preferred class", "fieldtype": "Data"},
				],
				"form_selector": ".booking-form",
			},
			"steps": [step(0, "thinking", 3100), step(1, "tool", 400, tool="read_block", summary="Read block: Booking form")],
		},
	)


def seed_running_turn(page, page_name):
	"""A turn persisted mid-build, the way the server stores one, so the streamed
	canvas frame shows the timeline the reader would see during a real build."""
	if api(page, "get", "Builder AI Session", params={"filters": json.dumps({"page": page_name})}):
		return
	build = session(page, page_name, "2026-09-10 10:20:00")
	message(page, build, "user", BUILD_PROMPT)
	message(
		page,
		build,
		"assistant",
		"",
		status="running",
		metadata={
			"steps": [
				step(0, "thinking", 3900),
				step(1, "tool", 600, tool="set_design_token", summary="Set token: stillpoint-ink"),
				step(2, "tool", 500, tool="set_design_token", summary="Set token: stillpoint-sage"),
				step(3, "tool", 2100, tool="search_images", summary="Searched for photos"),
				{"id": 4, "kind": "tool", "status": "running", "tool": "generate_page", "summary": "Building the page"},
			]
		},
	)


STREAM_YAML = """el: div
name: body
style: {display: flex, flexDirection: column, alignItems: center, backgroundColor: '#F4F1EA', color: '#1f2a24', fontFamily: Inter, minHeight: 100vh}
c:
  - el: section
    name: Hero
    style: {width: 100%, maxWidth: 960px, padding: '96px 40px 64px', display: flex, flexDirection: column, gap: 16px}
    c:
      - el: h1
        text: Stillpoint
        style: {fontSize: 72px, fontWeight: '600', letterSpacing: '-0.02em', lineHeight: '1'}
      - el: p
        text: Slow yoga in a quiet Indiranagar courtyard. Small classes, no mirrors, no music.
        style: {fontSize: 20px, color: '#5b5b56', maxWidth: 48ch}
      - el: a
        text: Book a first class
        style: {backgroundColor: '#3E5C4B', color: '#ffffff', padding: '14px 28px', borderRadius: 100px, width: fit-content}
  - el: section
    name: Schedule
    style: {width: 100%, maxWidth: 960px, padding: '0 40px', display: flex, flexDirection: column, gap: 16px}
    c:
      - el: h2
        text: This week
        style: {fontSize: 32px, fontWeight: '600'}
      - el: div
        style: {display: flex, justifyContent: space-between, borderBottom: '1px solid rgba(0,0,0,0.12)', paddingBottom: 12px}
        c:
          - {el: span, text: Morning flow}
          - {el: span, text: 'Mon, Wed, Fri, 7:00', style: {color: '#6b6b6b'}}
      - el: div
        style: {display: flex, justifyContent: space-between, borderBottom: '1px solid rgba(0,0,0,0.12)', paddingBottom: 12px}
        c:
          - {el: span, text: Slow yin}
          - {el: span, text: 'Tue, Thu, 19:00', style: {color: '#6b6b6b'}}
  - el: section
    name: Teachers
    style: {width: 100%, maxWidth: 960px, padding: '48px 40px', display: flex, flexDirection: column, gap: 16px}
    c:
      - el: h2
        text: Teachers
        style: {fontSize: 32px, fontWeight: '600'}
      - el: p
        text: Priya and Arjun have taught together since 2019.
"""


def publish_chunk(page_id, chunk, offset):
	kwargs = {"event": f"ai_chat_stream_{page_id}", "message": {"chunk": chunk, "kind": "page_yaml", "offset": offset}, "user": "Administrator"}
	subprocess.run(
		["bench", "--site", "docs.localhost", "execute", "frappe.publish_realtime", "--kwargs", json.dumps(kwargs)],
		cwd="/home/frappe/frappe-bench",
		check=True,
		capture_output=True,
	)


# --- browser-side stand-in provider ------------------------------------------

STAND_IN = [
	{
		"provider": "OpenRouter",
		"models": [
			{"name": MODEL, "label": "Claude Sonnet 5", "vision": True, "ready": True},
			{"name": "openrouter/openai/gpt-5.6-luna", "label": "GPT-5.6 Luna", "vision": True, "ready": True},
		],
	}
]


def mock_ai(page):
	page.route(SETUP_STATE, lambda route: route.fulfill(json={"message": {"configured": True, "models": 2, "providers": 1, "presets": []}}))
	page.route(MODELS_LIST, lambda route: route.fulfill(json={"message": STAND_IN}))


def unmock_ai(page):
	page.unroute(SETUP_STATE)
	page.unroute(MODELS_LIST)


def open_bob(page, title=STUDIO, mocked=True):
	unmock_ai(page) if not mocked else mock_ai(page)
	name = ensure_page(page, title, title.lower().replace(" ", "-"), studio_blocks() if title == STUDIO else [root([])])
	if title == STUDIO:
		seed_sessions(page, name)
	if title == STREAM:
		seed_running_turn(page, name)
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=All Pages")
	page.evaluate(f"localStorage.setItem('ai-selected-model', JSON.stringify('{MODEL}'))")
	open_editor(page, title)
	page.keyboard.press("Control+Shift+o")
	page.wait_for_selector("text=Bob AI")
	settle(page, 2500)


def clip(page, box, padding=0):
	area = {
		"x": max(box["x"] - padding, 0),
		"y": max(box["y"] - padding, 0),
		"width": box["width"] + 2 * padding,
		"height": box["height"] + 2 * padding,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=area)))


def composer(page, height=300):
	"""The bottom of the panel: context chips, prompt box, model picker and send."""
	box = page.locator(LEFT_PANEL).bounding_box()
	return clip(page, {"x": box["x"], "y": box["y"] + box["height"] - height, "width": box["width"], "height": height})


def open_setup(page):
	open_bob(page, mocked=False)
	page.get_by_role("button", name="Set up AI").click()
	page.wait_for_selector("text=Connect a model")
	settle(page, 1500)


def open_history(page):
	page.locator(f"{LEFT_PANEL} button:has([class*='lucide-history'])").click()
	page.wait_for_selector("text=Delete current chat")
	settle(page, 600)


# --- frames ------------------------------------------------------------------


@shot(SECTION, "meet-bob-1")
def meet_bob(page):
	open_bob(page)
	save(grab(page), SECTION, "meet-bob-1")


@shot(SECTION, "ai-provider-1")
def not_set_up(page):
	open_bob(page, mocked=False)
	save(grab(page, LEFT_PANEL, height=520), SECTION, "ai-provider-1")


@shot(SECTION, "ai-provider-2")
def pick_provider(page):
	open_setup(page)
	save(grab(page, DIALOG, height=620), SECTION, "ai-provider-2")


@shot(SECTION, "ai-provider-3")
def connect_provider(page):
	open_setup(page)
	page.locator(DIALOG).get_by_text("OpenRouter", exact=True).click()
	page.wait_for_selector("text=Connect OpenRouter")
	settle(page, 800)
	save(grab(page, DIALOG, height=620), SECTION, "ai-provider-3")


@shot(SECTION, "ai-provider-4")
def choose_models(page):
	"""The Models step sits behind a key check. A placeholder key and a browser-side
	"Connected" answer get past it without a provider call; Finish is never clicked,
	so nothing is saved."""
	open_setup(page)
	page.locator(DIALOG).get_by_text("OpenRouter", exact=True).click()
	page.wait_for_selector("text=Connect OpenRouter")
	page.route(VERIFY_KEY, lambda route: route.fulfill(json={"message": {"success": True, "severity": "ok", "message": "Connected"}}))
	page.get_by_placeholder("sk-or-").fill("sk-or-placeholder-for-docs")
	page.get_by_role("button", name="Test connection").click()
	page.wait_for_selector("text=Connected")
	page.get_by_role("button", name="Continue", exact=True).click()
	page.wait_for_selector("text=Choose models")
	settle(page, 800)
	save(grab(page, DIALOG, height=780), SECTION, "ai-provider-4")
	page.unroute(VERIFY_KEY)
	page.keyboard.press("Escape")


@shot(SECTION, "build-a-page-1")
def empty_page_suggestions(page):
	open_bob(page, title=BLANK)
	page.wait_for_selector("text=Tell me what you're building")
	settle(page, 800)
	save(grab(page, LEFT_PANEL, height=560), SECTION, "build-a-page-1")


@shot(SECTION, "build-a-page-2")
def typed_prompt(page):
	open_bob(page, title=BLANK)
	page.get_by_placeholder("Ask to create or edit this page").fill(BUILD_PROMPT)
	settle(page, 600)
	save(composer(page, 215), SECTION, "build-a-page-2")


@shot(SECTION, "build-a-page-4")
def build_stream(page):
	"""The page arriving on the canvas mid-build: the stream is replayed from the
	bench console, exactly as the server sends it, cumulative offsets and all."""
	open_bob(page, title=STREAM)
	page_id = page.url.rstrip("/").split("/")[-1]
	cuts = [STREAM_YAML.index("  - el: section\n    name: Schedule"), STREAM_YAML.index("  - el: section\n    name: Teachers")]
	pieces = [STREAM_YAML[: cuts[0]], STREAM_YAML[cuts[0] : cuts[1]], STREAM_YAML[cuts[1] :]]
	offset = 0
	for piece in pieces:
		publish_chunk(page_id, piece, offset)
		offset += len(piece)
		page.wait_for_timeout(1200)
	page.wait_for_selector("text=Building the page")
	settle(page, 1500)
	save(grab(page), SECTION, "build-a-page-4")


@shot(SECTION, "build-a-page-3")
def finished_build(page):
	open_bob(page)
	page.wait_for_selector("text=Built the page")
	save(grab(page, LEFT_PANEL), SECTION, "build-a-page-3")


@shot(SECTION, "edit-and-extend-1")
def attach_context(page):
	open_bob(page)
	select_block(page, "Stillpoint")
	page.locator(LEFT_PANEL).locator("button.border-dashed").click()
	page.wait_for_selector("text=Context:")
	settle(page, 500)
	save(composer(page, 320), SECTION, "edit-and-extend-1")


@shot(SECTION, "edit-and-extend-2")
def affected_blocks(page):
	open_bob(page)
	page.locator(LEFT_PANEL).get_by_text("2 blocks updated").click()
	page.locator(f"{LEFT_PANEL} .no-scrollbar.flex-1").evaluate("el => el.scrollTop = el.scrollHeight")
	settle(page, 500)
	box = page.locator(LEFT_PANEL).get_by_text(EDIT_REPLY[:30]).bounding_box()
	panel = page.locator(LEFT_PANEL).bounding_box()
	save(clip(page, {"x": panel["x"], "y": box["y"] - 100, "width": panel["width"], "height": 300}), SECTION, "edit-and-extend-2")


@shot(SECTION, "approvals-and-revert-1")
def approval_card(page):
	open_bob(page)
	open_history(page)
	page.get_by_text(FORM_PROMPT, exact=True).click()
	page.wait_for_selector("text=Needs your OK")
	settle(page, 800)
	box = page.locator(LEFT_PANEL).get_by_text("Needs your OK").bounding_box()
	panel = page.locator(LEFT_PANEL).bounding_box()
	save(clip(page, {"x": panel["x"], "y": box["y"] - 150, "width": panel["width"], "height": 320}), SECTION, "approvals-and-revert-1")


@shot(SECTION, "approvals-and-revert-2")
def session_switcher(page):
	open_bob(page)
	open_history(page)
	panel = page.locator(LEFT_PANEL).bounding_box()
	save(clip(page, {"x": panel["x"], "y": panel["y"], "width": panel["width"] + 340, "height": 240}), SECTION, "approvals-and-revert-2")


@shot(SECTION, "approvals-and-revert-3")
def revert_confirm(page):
	open_bob(page)
	page.locator(LEFT_PANEL).get_by_role("button", name="Revert").last.click()
	page.wait_for_selector("text=Revert this AI edit?")
	settle(page, 600)
	save(grab(page, DIALOG), SECTION, "approvals-and-revert-3")
	page.get_by_role("button", name="Cancel").click()


@shot(SECTION, "bob-cleanup")
def cleanup(page):
	"""Delete the scratch sessions, messages, pages and folder. Run last."""
	pages = api(page, "get", "Builder Page", params={"filters": json.dumps({"project_folder": FOLDER})})
	for doc in pages:
		for row in api(page, "get", "Builder AI Session", params={"filters": json.dumps({"page": doc["name"]})}):
			api(page, "delete", f"Builder AI Session/{row['name']}")
		api(page, "delete", f"Builder Page/{doc['name']}")
	for doc in api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})}):
		api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
