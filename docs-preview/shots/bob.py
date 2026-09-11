"""Bob screenshots. One @shot per frame, named <slug>-<n>.

The fixture site has no AI provider and no key, so the setup frames show the real
state. The chat frames need Bob switched on: they answer the two setup lookups
(ai_setup_state, get_ai_models) inside the browser with a stand-in provider that
never reaches the site, and read real Builder AI Session, Builder AI Message and
"Before AI edit" Builder Snapshot records seeded on copies of Fetch pages in the
folder "Docs reshoot bob": the home page (a testimonials turn, a hero copy edit and
an approval for dog-walker bookings), two emptied pages for the empty-page and
streamed-build frames, and a finished Walks page. Run "bob-cleanup" last.
"""

import copy
import io
import itertools
import json
import subprocess

import yaml
from PIL import Image

from capture import DIALOG, LEFT_PANEL, SITE, grab, open_editor, save, select_block, settle, shot

SECTION = "bob"
GROUP = "Fetch"
FOLDER = "Docs reshoot bob"
FETCH_HOME = "fetch. · The collar everyone's been talking about"
FETCH_HELP = "Help · fetch."
HOME = "Docs reshoot bob home"
BLANK = "Docs reshoot bob blank"
STREAM = "Docs reshoot bob stream"
WALKS = "Docs reshoot bob walks"
MODEL = "openrouter/anthropic/claude-sonnet-5"
SETUP_STATE = "**/api/method/builder.ai.api.ai_setup_state"
MODELS_LIST = "**/api/method/builder.ai.api.get_ai_models"
VERIFY_KEY = "**/api/method/builder.ai.api.verify_ai_key"

BUILD_PROMPT = (
	"Build a Walks page for fetch.: our walkers take up to four dogs to the park, twice a day. Playful like "
	"the home page, with rounded color blocks and big dog photos. Sections: a hero, how a walk works, the "
	"walkers, prices, and a book-a-walk button."
)
BUILD_REPLY = (
	"Built Walks to match the home page: the cream background, rounded tiles in butter, sky and orange, and "
	"a dog photo in the hero. Next I'd connect Book a walk to a form so requests are saved."
)
TESTIMONIALS_PROMPT = (
	"Add a testimonials section to the home page: three short reviews from dog owners on rounded cards, "
	"just above the final call to action."
)
TESTIMONIALS_REPLY = (
	"Added “The reviews are in.” above the call to action: three owner quotes on white rounded cards with "
	"orange stars, each one signed by the dog."
)
HERO_PROMPT = "Make the hero headline sound like people are already talking about the collar, and put the price under it."
HERO_REPLY = "Changed the headline to “The collar everyone's been talking about.” and ended the line under it with the $29 price and the guarantee."
WALK_PROMPT = "Take dog-walker bookings on the home page."
OLD_HEADLINE = "A really good collar for dogs."
OLD_SUB = "Webbing rated for a sled team, hardware that laughs at the lake, and a buckle you can work one-handed while holding coffee."

TANG = "var(--5aa73529-2af7-481c-81ac-24ddfd90e057, #EF7215)"
BUTTER = "var(--5e846b72-2956-46cf-8d6b-902474f5a189, #F6D6A8)"
SKY = "var(--a67ae9a2-0af6-4dc0-8d93-818ad8bb94da, #B8D8E8)"
INK = "var(--a1ed5e92-70d7-41e3-8f44-75c0dd4f7d79, #2A2118)"
COCOA = "var(--f7d7669e-e366-41c4-8232-f258fa0f0f58, #8A6B4F)"
CREAM = "var(--27d7563e-4a73-406b-8dae-57d8963e3633, #FBF5EC)"
FRENCHIE = "https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&q=80&w=1200"
RETRIEVER = "https://images.unsplash.com/photo-1530281700549-e82e7bf110d6?auto=format&fit=crop&q=80&w=1800"


# --- the Walks page, in the compact YAML shape the build stream carries --------


def text(element, content, name, **style):
	return {"el": element, "name": name, "text": content, "style": style}


def box(name, children, **style):
	return {"el": "div", "name": name, "style": style, "c": children}


def display(content, name, size="64px"):
	return text("p", content, name, color=INK, fontFamily="Baloo 2", fontSize=size, fontWeight="800", letterSpacing="-0.015em", lineHeight="1.06")


def body(content, name, color=COCOA, **style):
	return text("p", content, name, **{"color": color, "fontFamily": "Inter", "fontSize": "13.5px", "lineHeight": "1.7", **style})


def pill(content, name, background=TANG, color="#FFF8EF", size="17px", padding="17px 28px"):
	styles = {"backgroundColor": background, "color": color, "borderRadius": "999px", "fontFamily": "Baloo 2", "fontWeight": "700"}
	return text("a", content, name, fontSize=size, padding=padding, lineHeight="1", width="fit-content", textDecoration="none", **styles)


def section(name, children, **style):
	base = {"display": "flex", "flexDirection": "column", "width": "100%", "maxWidth": "1080px", "padding": "0 28px 56px"}
	return box(name, children, **{**base, **style})


def photo(name, src, alt, height):
	image = {"el": "img", "name": f"Image · {alt}", "attrs": {"src": src, "alt": alt}, "style": {"width": "100%", "height": "100%", "objectFit": "cover", "display": "block"}}
	return box(name, [image], borderRadius="28px", overflow="hidden", height=height, width="100%", display="flex")


def tile(title, copy_text, background, ink=INK, muted=COCOA):
	heading = text("p", title, f"Tile T · {title}", color=ink, fontFamily="Baloo 2", fontSize="23px", fontWeight="700", lineHeight="1.06")
	return box(f"Tile · {title}", [heading, body(copy_text, f"Tile B · {title}", color=muted, marginTop="6px")], backgroundColor=background, borderRadius="24px", padding="24px 24px 26px", display="flex", flexDirection="column", flexGrow="1", flexBasis="0px")


def nav():
	links = [text("a", label, label, color=INK, fontSize="12px", fontWeight="700", textDecoration="none") for label in ("The collar", "Walks", "Help")]
	links.append(pill("Book a walk", "Nav CTA", size="13px", padding="10px 16px"))
	brand = text("p", "fetch.", "Brand", color=INK, fontFamily="Baloo 2", fontSize="24px", fontWeight="800")
	row = box("Nav Links", links, display="flex", alignItems="center", gap="22px")
	return box("Nav", [brand, row], display="flex", justifyContent="space-between", alignItems="center", width="100%", maxWidth="1080px", padding="22px 28px 34px")


def hero():
	kicker = text("p", "fetch. walks · four dogs max · twice a day", "Hero Kicker", color=TANG, fontSize="11px", fontWeight="700", letterSpacing="0.12em", textTransform="uppercase")
	lead = body("Same walker every week, an hour at the park, and a photo of every good sniff. Mornings or evenings, $18 a walk.", "Hero Sub", fontSize="16px", maxWidth="460px", marginTop="16px")
	cta = box("Hero CTA Row", [pill("Book a walk · $18", "Hero CTA")], display="flex", marginTop="26px")
	copy_col = box("Hero Copy", [kicker, display("The best hour of their day.", "Hero Headline", size="64px"), lead, cta], display="flex", flexDirection="column", flexGrow="1.1", flexBasis="0px", paddingTop="40px")
	caption = text("p", "Pickle, Tuesday mornings, never late", "Hero Photo Caption", color=COCOA, fontSize="10px", fontWeight="700", letterSpacing="0.12em", textTransform="uppercase", textAlign="center", marginTop="10px")
	block = box("Hero Photo Block", [photo("Hero Photo", FRENCHIE, "Frenchie waiting for a walk", "400px"), caption], backgroundColor=BUTTER, borderRadius="32px", padding="14px 14px 16px", display="flex", flexDirection="column")
	photo_col = box("Hero Photo Col", [block], display="flex", flexDirection="column", flexGrow="1", flexBasis="0px")
	return section("Section · Hero", [box("Hero Row", [copy_col, photo_col], display="flex", gap="48px", width="100%")])


def steps():
	row = box(
		"Steps Row",
		[
			tile("Pick a slot", "Mornings at 7 or evenings at 5. Book one walk or keep the same slot every week.", BUTTER),
			tile("Meet your walker", "A free fifteen-minute hello at your door before the first walk. Treats are on us.", SKY),
			tile("Get the photos", "A photo and the route after every walk, sent before your dog has even dried off.", TANG, ink="#FFF4E8", muted="#FFF4E8"),
		],
		display="flex",
		gap="16px",
		width="100%",
	)
	return section("Section · Steps", [display("How a walk works.", "Steps Heading", size="36px"), box("Gap", [], height="20px"), row])


def walkers():
	cards = [
		tile("Asha", "Walks the east side. Has never lost a ball, has lost several shoes.", "#FFFFFF"),
		tile("Tom", "Walks the park loop. Knows every dog on the route by name and by snack.", "#FFFFFF"),
	]
	column = box("Walker Cards", cards, display="flex", flexDirection="column", gap="16px", flexGrow="1", flexBasis="0px")
	lake = box("Walkers Photo", [photo("Lake Photo", RETRIEVER, "Retriever back from the lake", "320px")], flexGrow="1.4", flexBasis="0px", display="flex")
	row = box("Walkers Row", [lake, column], display="flex", gap="16px", width="100%")
	return section("Section · Walkers", [display("Meet the walkers.", "Walkers Heading", size="36px"), box("Gap", [], height="20px"), row])


def prices():
	card = box(
		"Prices Card",
		[
			text("p", "One walk, $18. Ten walks, $160.", "Prices Headline", color="#FFF4E8", fontFamily="Baloo 2", fontSize="40px", fontWeight="800", lineHeight="1.06"),
			body("Cancel any time before 9 the night before. Rainy days count, puddles included.", "Prices Sub", color="#FFF4E8", fontSize="15px", marginTop="12px"),
			box("Prices CTA Row", [pill("Book a walk", "Prices CTA", background="#FFF8EF", color=INK)], display="flex", marginTop="22px"),
		],
		backgroundColor=TANG,
		borderRadius="32px",
		padding="44px 48px",
		display="flex",
		flexDirection="column",
	)
	return section("Section · Prices", [card])


def walks_page():
	root = {"display": "flex", "flexDirection": "column", "alignItems": "center", "backgroundColor": CREAM, "color": INK, "fontFamily": "Inter", "minHeight": "100vh", "width": "100%"}
	return {"el": "div", "name": "Root", "style": root, "c": [nav(), hero(), steps(), walkers(), prices()]}


def to_blocks(node, ids=None):
	"""The YAML shape as saved blocks, for the finished Walks page."""
	ids = ids or itertools.count(1)
	block = {"element": node["el"], "blockId": f"walks{next(ids):05d}", "blockName": node.get("name", ""), "baseStyles": node.get("style", {})}
	block.update(attributes=node.get("attrs", {}), children=[to_blocks(child, ids) for child in node.get("c", [])])
	if "text" in node:
		block["innerHTML"] = node["text"]
	return block


def empty_root(blocks):
	"""Keep only the Fetch root and its styles, so Bob sees an empty Fetch-styled page."""
	return [{**blocks[0], "children": []}]


# --- fixture state ---------------------------------------------------------


def csrf_token(page):
	if not page.url.startswith(SITE):
		page.goto(f"{SITE}/builder")
		page.wait_for_selector("text=All Pages")
	return page.evaluate("window.csrf_token")


def call(page, endpoint, **kwargs):
	headers = {"X-Frappe-CSRF-Token": csrf_token(page)}
	response = page.request.post(f"{SITE}/api/method/{endpoint}", data=kwargs, headers=headers)
	body_json = response.json()
	if not response.ok:
		raise RuntimeError(body_json.get("exception") or body_json)
	return body_json.get("message")


def names(browser, doctype, **filters):
	rows = call(browser, "frappe.client.get_list", doctype=doctype, filters=filters, limit_page_length=100)
	return [row["name"] for row in rows]


def insert(page, doc):
	return call(page, "frappe.client.insert", doc=json.dumps(doc))["name"]


def find(blocks, block_name):
	for block in blocks:
		if block.get("blockName") == block_name:
			return block
		found = find(block.get("children") or [], block_name)
		if found:
			return found


def scratch_page(page, title, source, edit):
	"""Copy a Fetch page into the scratch folder as `title` with its blocks replaced by `edit(blocks)`."""
	if not names(page, "Builder Project Folder", folder_name=FOLDER):
		insert(page, {"doctype": "Builder Project Folder", "folder_name": FOLDER})
	source_name = names(page, "Builder Page", page_title=source, project_folder=GROUP)[0]
	doc = call(page, "builder.api.duplicate_page", page_name=source_name)
	# a cloned script keeps the source's file, so deleting the clone later would delete the Fetch page's file
	for row in doc["client_scripts"]:
		call(page, "frappe.client.set_value", doctype="Builder Client Script", name=row["builder_script"], fieldname={"public_url": ""})
	blocks = json.dumps(edit(json.loads(doc.get("draft_blocks") or doc["blocks"])))
	values = {"page_title": title, "project_folder": FOLDER, "blocks": blocks, "draft_blocks": blocks}
	call(page, "frappe.client.set_value", doctype="Builder Page", name=doc["name"], fieldname=values)
	return call(page, "frappe.client.get", doctype="Builder Page", name=doc["name"])


def snapshot(page, doc, blocks):
	"""A "Before AI edit" version holding `blocks`, the way a turn that changed the page leaves one."""
	data = {"draft_blocks": json.dumps(blocks), "page_data_script": doc.get("page_data_script"), "client_scripts": [{"builder_script": row["builder_script"]} for row in doc["client_scripts"]]}
	return insert(page, {"doctype": "Builder Snapshot", "reference_doctype": "Builder Page", "reference_name": doc["name"], "data": json.dumps(data), "label": "Before AI edit", "snapshot_type": "AI"})


def step(step_id, kind, ms, **fields):
	return {"id": step_id, "kind": kind, "status": "done", "ms": ms, **fields}


def message(page, session_name, role, content, status="", metadata=None, message_type="chat"):
	doc = {"session": session_name, "role": role, "message_type": message_type, "task_type": "agent", "status": status, "content": content}
	insert(page, {"doctype": "Builder AI Message", **doc, "metadata_json": json.dumps(metadata) if metadata else ""})


def session(page, page_name, when):
	return insert(page, {"doctype": "Builder AI Session", "page": page_name, "session_user": "Administrator", "status": "Active", "selected_model": MODEL, "last_interaction_on": when})


def before_testimonials(blocks):
	earlier = copy.deepcopy(blocks)
	root = earlier[0]
	root["children"] = [child for child in root["children"] if child.get("blockName") != "Section · Reviews"]
	return earlier


def before_hero_edit(blocks):
	earlier = copy.deepcopy(blocks)
	find(earlier, "Hero Headline")["innerHTML"] = OLD_HEADLINE
	find(earlier, "Hero Sub")["innerHTML"] = OLD_SUB
	return earlier


def seed_home(page, doc):
	blocks = json.loads(doc["draft_blocks"])
	chat = session(page, doc["name"], "2026-09-10 10:05:00")
	message(page, chat, "user", TESTIMONIALS_PROMPT)
	message(
		page,
		chat,
		"assistant",
		TESTIMONIALS_REPLY,
		status="complete",
		metadata={
			"steps": [
				step(0, "thinking", 3400),
				step(1, "tool", 400, tool="query_blocks", summary="Searched the page"),
				step(2, "tool", 300, tool="read_block", summary="Read block: Section · Tiles"),
				step(3, "tool", 9800, tool="add_block", summary="Add block"),
				step(4, "tool", 5900, tool="preview_page", summary="Checked how it looks"),
			],
			"affectedBlocks": [{"block_id": blocks[0]["blockId"], "blockName": "Root", "element": "div", "changedProps": ["added child"]}],
			"revertSnapshot": snapshot(page, doc, before_testimonials(blocks)),
			"debug": {"elapsedMs": 23000},
		},
	)
	headline, sub = find(blocks, "Hero Headline"), find(blocks, "Hero Sub")
	message(page, chat, "user", HERO_PROMPT, metadata={"selectedBlockContext": [{"id": headline["blockId"], "label": "Hero Headline"}]})
	message(
		page,
		chat,
		"assistant",
		HERO_REPLY,
		status="complete",
		metadata={
			"steps": [
				step(0, "thinking", 2400),
				step(1, "tool", 300, tool="read_block", summary="Read block: Hero Sub"),
				step(2, "tool", 500, tool="update_blocks", summary="Update blocks"),
			],
			"affectedBlocks": [
				{"block_id": headline["blockId"], "blockName": "Hero Headline", "element": "p", "changedProps": ["text"]},
				{"block_id": sub["blockId"], "blockName": "Hero Sub", "element": "p", "changedProps": ["text"]},
			],
			"revertSnapshot": snapshot(page, doc, before_hero_edit(blocks)),
			"debug": {"elapsedMs": 11000},
		},
	)
	seed_walk_bookings(page, doc["name"])


def seed_walk_bookings(page, page_name):
	chat = session(page, page_name, "2026-09-10 09:40:00")
	message(page, chat, "user", WALK_PROMPT)
	fields = [
		{"fieldname": "owner_name", "label": "Your name", "fieldtype": "Data"},
		{"fieldname": "email", "label": "Email", "fieldtype": "Data"},
		{"fieldname": "dog_name", "label": "Dog's name", "fieldtype": "Data"},
		{"fieldname": "walk_date", "label": "Walk date", "fieldtype": "Date"},
		{"fieldname": "slot", "label": "Slot", "fieldtype": "Select", "options": "Morning\nEvening"},
	]
	message(
		page,
		chat,
		"assistant",
		"Create a new DocType 'Dog Walk Booking' with 5 field(s)?",
		status="pending_action",
		message_type="clarification",
		metadata={
			"status": "pending_action",
			"kind": "create_doctype",
			"payload": {"name": "Dog Walk Booking", "fields": fields},
			"steps": [step(0, "thinking", 3100), step(1, "tool", 600, tool="list_doctypes", summary="Looked for existing data")],
		},
	)


def seed_walks_build(page, doc):
	chat = session(page, doc["name"], "2026-09-10 10:20:00")
	message(page, chat, "user", BUILD_PROMPT)
	message(
		page,
		chat,
		"assistant",
		BUILD_REPLY,
		status="complete",
		metadata={
			"steps": [
				step(0, "thinking", 4200),
				step(1, "tool", 900, tool="query_records", summary="Read the pages"),
				step(2, "tool", 500, tool="query_records", summary="Read the design tokens"),
				step(3, "tool", 2100, tool="search_images", summary="Searched for photos"),
				step(4, "tool", 36000, tool="generate_page", summary="Built the page"),
				step(5, "tool", 400, tool="set_page_settings", summary="Updated page settings"),
				step(6, "tool", 6400, tool="preview_page", summary="Checked how it looks"),
			],
			"revertSnapshot": snapshot(page, doc, empty_root(json.loads(doc["draft_blocks"]))),
			"debug": {"elapsedMs": 58000},
		},
	)


def seed_running_turn(page, doc):
	"""A turn persisted mid-build, the way the server stores one, so the streamed
	canvas frame shows the timeline the reader would see during a real build."""
	chat = session(page, doc["name"], "2026-09-10 10:20:00")
	message(page, chat, "user", BUILD_PROMPT)
	message(
		page,
		chat,
		"assistant",
		"",
		status="running",
		metadata={
			"steps": [
				step(0, "thinking", 3900),
				step(1, "tool", 900, tool="query_records", summary="Read the pages"),
				step(2, "tool", 500, tool="query_records", summary="Read the design tokens"),
				step(3, "tool", 2100, tool="search_images", summary="Searched for photos"),
				{"id": 4, "kind": "tool", "status": "running", "tool": "generate_page", "summary": "Building the page"},
			]
		},
	)


SCRATCH = {
	HOME: (FETCH_HOME, lambda blocks: blocks, seed_home),
	BLANK: (FETCH_HELP, empty_root, None),
	STREAM: (FETCH_HELP, empty_root, seed_running_turn),
	WALKS: (FETCH_HELP, lambda blocks: [{**to_blocks(walks_page()), "originalElement": "body"}], seed_walks_build),
}


def ensure_scratch(page, title):
	if names(page, "Builder Page", page_title=title, project_folder=FOLDER):
		return
	source, edit, seed = SCRATCH[title]
	doc = scratch_page(page, title, source, edit)
	if seed:
		seed(page, doc)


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


def open_bob(page, title=HOME, mocked=True):
	unmock_ai(page) if not mocked else mock_ai(page)
	ensure_scratch(page, title)
	page.evaluate(f"localStorage.setItem('ai-selected-model', JSON.stringify('{MODEL}'))")
	open_editor(page, title, folder=FOLDER)
	page.keyboard.press("Control+Shift+o")
	page.wait_for_selector("text=Bob AI")
	settle(page, 2500)


def clip(page, box_area, padding=0):
	area = {
		"x": max(box_area["x"] - padding, 0),
		"y": max(box_area["y"] - padding, 0),
		"width": box_area["width"] + 2 * padding,
		"height": box_area["height"] + 2 * padding,
	}
	return Image.open(io.BytesIO(page.screenshot(clip=area)))


def composer(page, height=300):
	"""The bottom of the panel: context chips, prompt box, model picker and send."""
	panel = page.locator(LEFT_PANEL).bounding_box()
	return clip(page, {"x": panel["x"], "y": panel["y"] + panel["height"] - height, "width": panel["width"], "height": height})


def open_setup(page):
	open_bob(page, mocked=False)
	page.get_by_role("button", name="Set up AI").click()
	page.wait_for_selector("text=Connect a model")
	settle(page, 1500)


def open_history(page):
	page.locator(f"{LEFT_PANEL} button:has([class*='lucide-history'])").click()
	page.wait_for_selector("text=Delete current chat")
	settle(page, 600)


def session_title(prompt, limit=44):
	return prompt if len(prompt) <= limit else prompt[: limit - 1].rstrip() + "…"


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
	"""The Walks page arriving on the canvas mid-build: the stream is replayed from the
	bench console, exactly as the server sends it, cumulative offsets and all."""
	open_bob(page, title=STREAM)
	page_id = page.url.rstrip("/").split("/")[-1]
	document = yaml.safe_dump(walks_page(), sort_keys=False, allow_unicode=True, width=1000)
	cuts = [document.index(f"- el: div\n  name: Section · {name}") for name in ("Steps", "Walkers", "Prices")]
	pieces = [document[: cuts[0]], document[cuts[0] : cuts[1]], document[cuts[1] : cuts[2]]]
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
	open_bob(page, title=WALKS)
	page.wait_for_selector("text=Built the page")
	save(grab(page, LEFT_PANEL), SECTION, "build-a-page-3")


@shot(SECTION, "edit-and-extend-1")
def attach_context(page):
	open_bob(page)
	select_block(page, "The collar everyone's been talking about.")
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
	reply = page.locator(LEFT_PANEL).get_by_text(HERO_REPLY[:30]).bounding_box()
	panel = page.locator(LEFT_PANEL).bounding_box()
	save(clip(page, {"x": panel["x"], "y": reply["y"] - 100, "width": panel["width"], "height": 300}), SECTION, "edit-and-extend-2")


@shot(SECTION, "approvals-and-revert-1")
def approval_card(page):
	open_bob(page)
	open_history(page)
	page.get_by_text(session_title(WALK_PROMPT), exact=True).click()
	page.wait_for_selector("text=Needs your OK")
	settle(page, 800)
	card = page.locator(LEFT_PANEL).get_by_text("Needs your OK").bounding_box()
	panel = page.locator(LEFT_PANEL).bounding_box()
	save(clip(page, {"x": panel["x"], "y": card["y"] - 150, "width": panel["width"], "height": 320}), SECTION, "approvals-and-revert-1")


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


def delete_scratch_page(page, name):
	doc = call(page, "frappe.client.get", doctype="Builder Page", name=name)
	for chat in names(page, "Builder AI Session", page=name):
		call(page, "frappe.client.delete", doctype="Builder AI Session", name=chat)
	for version in names(page, "Builder Snapshot", reference_doctype="Builder Page", reference_name=name):
		call(page, "frappe.client.delete", doctype="Builder Snapshot", name=version)
	call(page, "frappe.client.delete", doctype="Builder Page", name=name)
	for row in doc["client_scripts"]:
		script = row["builder_script"]
		if names(page, "Builder Client Script", name=script):
			delete_cloned_script(page, script)
	return [row["builder_script"] for row in doc["client_scripts"]]


def delete_cloned_script(page, script):
	url = call(page, "frappe.client.get_value", doctype="Builder Client Script", filters={"name": script}, fieldname="public_url")["public_url"] or ""
	# a clone with its own file names the file after itself; any other file may be a Fetch page's, so move off it first
	if not url.rsplit("/", 1)[-1].startswith(f"{script}-"):
		call(page, "frappe.client.set_value", doctype="Builder Client Script", name=script, fieldname={"public_url": ""})
	call(page, "frappe.client.delete", doctype="Builder Client Script", name=script)


@shot(SECTION, "bob-cleanup")
def cleanup(page):
	"""Delete the scratch sessions and messages, AI versions, pages, cloned scripts and the folder. Run last."""
	pages = names(page, "Builder Page", project_folder=FOLDER)
	chats = names(page, "Builder AI Session", page=["in", pages or ["-"]])
	scripts = [script for name in pages for script in delete_scratch_page(page, name)]
	if names(page, "Builder Project Folder", folder_name=FOLDER):
		call(page, "builder.api.delete_folder", folder_name=FOLDER)
	left = {
		"pages": names(page, "Builder Page", page_title=["like", "Docs reshoot bob%"]),
		"sessions": names(page, "Builder AI Session", page=["in", pages or ["-"]]),
		"messages": names(page, "Builder AI Message", session=["in", chats or ["-"]]),
		"versions": names(page, "Builder Snapshot", reference_name=["in", pages or ["-"]]),
		"scripts": names(page, "Builder Client Script", name=["in", scripts or ["-"]]),
		"folder": names(page, "Builder Project Folder", folder_name=FOLDER),
	}
	print(f"deleted {len(pages)} scratch pages; left behind: {left}")
