"""build-a-page-1: type a prompt in the Bob AI tab, send, the timeline fills, the canvas streams the page in, the reply lands.

The site has no AI provider, so nothing reaches a model: the setup lookups and the
run call are answered inside the browser, and a bench process replays the turn
over the real ai_chat_* realtime events, streaming Fetch's home page as the build.
"""

import json
import re
import subprocess
import time

import yaml

from harness import PYTHON, copy_page, open_page, record

MODEL = "openrouter/anthropic/claude-sonnet-5"
PROMPT = "A landing page for fetch., a GPS dog collar. Bright and playful, with features, reviews and a pre-order button."
REPLY = (
	"Built fetch. around a bold hero with the collar, then feature tiles, the lake story, reviews and a pre-order "
	"card. Next I'd connect the pre-order button to a form so signups are saved."
)
STAND_IN = [
	{
		"provider": "OpenRouter",
		"models": [{"name": MODEL, "label": "Claude Sonnet 5", "vision": True, "ready": True}],
	}
]

EMITTER = r'''
import json, os, sys, time
import frappe

cfg = json.load(open(sys.argv[1]))
frappe.init(site="docs.localhost", sites_path="/home/frappe/frappe-bench/sites")
frappe.connect()
frappe.set_user("Administrator")
page = cfg["page"]
deadline = time.time() + 180
while not os.path.exists(cfg["trigger"]):
	if time.time() > deadline:
		sys.exit("no trigger")
	time.sleep(0.03)

def emit(base, message):
	frappe.publish_realtime(f"{base}_{page}", message, user="Administrator")

def step(**fields):
	emit("ai_chat_step", fields)

emit("ai_chat_progress", {"message": "Thinking with Claude Sonnet 5"})
step(id=0, kind="thinking", status="running")
time.sleep(1.6)
step(id=0, kind="thinking", status="done", ms=1600)
for sid, tool, summary, ms in cfg["tools"]:
	step(id=sid, kind="tool", tool=tool, summary=summary, status="running")
	time.sleep(ms / 1000)
	step(id=sid, kind="tool", tool=tool, summary=summary, status="done", ms=ms)
build_id = len(cfg["tools"]) + 1
step(id=build_id, kind="tool", tool="generate_page", summary="Building the page", status="running")
offset = 0
started = time.time()
for chunk in cfg["chunks"]:
	emit("ai_chat_stream", {"chunk": chunk, "kind": "page_yaml", "offset": offset})
	offset += len(chunk)
	time.sleep(cfg["chunk_gap"])
emit("ai_chat_tool_batch", {"operations": [{"tool_name": "generate_page", "args": {"blocks": cfg["blocks"]}}]})
build_ms = int((time.time() - started) * 1000)
step(id=build_id, kind="tool", tool="generate_page", summary="Built the page", status="done", ms=build_ms)
time.sleep(0.6)

steps = [{"id": 0, "kind": "thinking", "status": "done", "ms": 1600}]
steps += [{"id": sid, "kind": "tool", "tool": tool, "summary": summary, "status": "done", "ms": ms} for sid, tool, summary, ms in cfg["tools"]]
steps.append({"id": build_id, "kind": "tool", "tool": "generate_page", "summary": "Built the page", "status": "done", "ms": build_ms})
session = frappe.get_all("Builder AI Session", filters={"page": page}, order_by="modified desc", pluck="name")[0]
for role, content, status, metadata in (
	("user", cfg["prompt"], "", None),
	("assistant", cfg["reply"], "complete", {"steps": steps}),
):
	frappe.get_doc({
		"doctype": "Builder AI Message", "session": session, "role": role, "message_type": "chat",
		"task_type": "agent", "status": status, "content": content,
		"metadata_json": json.dumps(metadata) if metadata else "",
	}).insert(ignore_permissions=True)
	time.sleep(0.05)
frappe.db.commit()
emit("ai_chat_complete", {"message": cfg["reply"]})
'''


def compact(block):
	"""The agent's compact YAML node for a block; component instances arrive with the final apply."""
	node = {"el": block.get("element") or "div"}
	if block.get("blockName"):
		node["name"] = block["blockName"]
	for key, short in (("baseStyles", "style"), ("tabletStyles", "t_style"), ("mobileStyles", "m_style")):
		if block.get(key):
			node[short] = block[key]
	attrs = {k: v for k, v in (block.get("attributes") or {}).items() if k in ("src", "alt", "href")}
	if attrs:
		node["attrs"] = attrs
	text = re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", block.get("innerHTML") or "")).strip()
	if text:
		node["text"] = text
	children = [compact(child) for child in block.get("children") or [] if not child.get("extendedFromComponent")]
	if children:
		node["c"] = children
	return node


def chunks(text, count):
	lines = text.splitlines(keepends=True)
	size = max(1, len(lines) // count)
	return ["".join(lines[i : i + size]) for i in range(0, len(lines), size)]


def setup(site):
	name = copy_page(site, "Fetch", "fetch. · The collar everyone's been talking about", "Build")
	doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
	blocks = json.loads(doc["draft_blocks"])
	root = blocks[0]
	blank = [{**{k: v for k, v in root.items() if k != "children"}, "children": []}]
	site.set_value("Builder Page", name, draft_blocks=json.dumps(blank))
	stream = yaml.safe_dump(compact(root), sort_keys=False, allow_unicode=True, width=100000)
	return {"name": name, "blocks": blocks, "chunks": chunks(stream, 34)}


def mock_ai(page):
	page.route(
		"**/api/method/builder.ai.api.ai_setup_state",
		lambda route: route.fulfill(json={"message": {"configured": True, "models": 1, "providers": 1, "presets": []}}),
	)
	page.route("**/api/method/builder.ai.api.get_ai_models", lambda route: route.fulfill(json={"message": STAND_IN}))
	page.route("**/api/method/builder.ai.api.run", lambda route: route.fulfill(json={"message": {"status": "started"}}))


def start_emitter(rec, state):
	trigger = rec.workdir / "go"
	trigger.unlink(missing_ok=True)
	config = rec.workdir / "turn.json"
	config.write_text(
		json.dumps(
			{
				"page": state["name"],
				"trigger": str(trigger),
				"prompt": PROMPT,
				"reply": REPLY,
				"tools": [[1, "set_design_token", "Set token: fetch-orange", 500], [2, "search_images", "Searched for photos", 900]],
				"chunks": state["chunks"],
				"chunk_gap": 0.24,
				"blocks": state["blocks"],
			}
		)
	)
	script = rec.workdir / "emitter.py"
	script.write_text(EMITTER)
	process = subprocess.Popen([PYTHON, str(script), str(config)], cwd="/home/frappe/frappe-bench/sites")
	return process, trigger


def storyline(rec, state):
	page = rec.pg
	mock_ai(page)
	page.goto("http://docs.localhost:8000/builder")
	page.wait_for_selector("text=All Pages")
	page.evaluate(f"localStorage.setItem('ai-selected-model', JSON.stringify('{MODEL}'))")
	open_page(page, state["name"])
	page.keyboard.press("Control+Shift+o")
	page.wait_for_selector("text=Bob AI")
	page.wait_for_timeout(3000)
	process, trigger = start_emitter(rec, state)
	time.sleep(4)
	try:
		box = page.get_by_placeholder("Ask to create or edit this page")
		rec.jump(760, 700)
		rec.cap()
		rec.still(40)
		bx, by = rec.center(box.bounding_box())
		rec.move_to(bx, by, 40)
		rec.still(6)
		rec.click(bx, by)
		rec.hold(8)
		rec.cam(1.25, (560, 470))
		rec.type_text(PROMPT, per_char=2)
		rec.still(24)
		send = page.locator(".page-builder button:has(.lucide-arrow-up)").first
		sx, sy = rec.center(send.bounding_box())
		rec.move_to(sx, sy, 30)
		rec.still(8)
		rec.click(sx, sy)
		trigger.touch()
		reply = page.get_by_text(REPLY[:40])
		rec.live(until=lambda: process.poll() is not None and reply.is_visible(), timeout=90000)
		rec.live(ms=1500)
		rec.still(110)
		rec.cam(1.0, (720, 450))
		rec.still(40)
	finally:
		if process.poll() is None:
			process.kill()


if __name__ == "__main__":
	record("build-a-page-1", "bob", storyline, setup)
