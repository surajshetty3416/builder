"""Shared recorder for the docs clips, built on the demo-video skill.

The verbs mirror the skill's capture_template.py: one Playwright step per frame
into frames/ plus meta.json, then the skill's compositor.py renders the MP4.
Scratch pages live in the folder "Docs clips" and are removed after every run.

    /home/frappe/frappe-bench/env/bin/python docs-preview/clips/<slug>-<n>.py
"""

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from capture import DOCS, SITE, login, settle  # noqa: E402
from fixtures import Site  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

SKILL = Path("/root/.claude/skills/demo-video")
PYTHON = "/home/frappe/frappe-bench/env/bin/python"
WORKROOT = Path("/tmp/docs-clips")
FOLDER = "Docs clips"
VIEWPORT = (1440, 900)
FPS = 60
MAX_BYTES = 4 * 1024 * 1024
GLYPH = {"Control": "Ctrl", "Meta": "Cmd", "Shift": "Shift", "Alt": "Alt", "Escape": "Esc"}


class Recorder:
	"""The skill's harness verbs bound to one page; `switch` moves the camera to another tab."""

	def __init__(self, page, workdir):
		self.pg = page
		self.frames_dir = workdir / "frames"
		self.workdir = workdir
		shutil.rmtree(self.frames_dir, ignore_errors=True)
		self.frames_dir.mkdir(parents=True)
		self.meta = {
			"dsf": 1,
			"fps": FPS,
			"clip": {"x": 0, "y": 0, "width": VIEWPORT[0], "height": VIEWPORT[1]},
			"frames": [],
			"clicks": [],
			"keys": [],
		}
		self.n = 0
		self.z, self.fx, self.fy = 1.0, VIEWPORT[0] / 2, VIEWPORT[1] / 2
		self.mx, self.my = VIEWPORT[0] / 2, VIEWPORT[1] / 2

	def entry(self, **extra):
		return {
			"cx": round(self.fx, 1),
			"cy": round(self.fy, 1),
			"z": round(self.z, 3),
			"mx": round(self.mx, 1),
			"my": round(self.my, 1),
			**extra,
		}

	def shot(self):
		path = self.frames_dir / f"f{self.n:05d}.jpg"
		self.pg.screenshot(path=str(path), type="jpeg", quality=92)
		self.n += 1

	def cap(self):
		self.shot()
		self.meta["frames"].append(self.entry())

	def hold(self, n):
		for _ in range(n):
			self.cap()

	def still(self, n):
		self.shot()
		self.meta["frames"].append(self.entry(repeat=n))

	def live(self, ms=None, until=None, timeout=15000):
		"""Capture while the app works, at real speed: each shot repeats for the wall time it covered."""
		start = last = time.monotonic()
		while True:
			self.shot()
			now = time.monotonic()
			self.meta["frames"].append(self.entry(repeat=max(1, round((now - last) * FPS))))
			last = now
			elapsed = (now - start) * 1000
			if ms is not None and elapsed >= ms:
				return
			if until is not None and until():
				return
			if elapsed > timeout:
				raise TimeoutError("live() waited too long")

	def cam(self, z, focus):
		self.z = z
		self.fx, self.fy = focus

	def jump(self, x, y):
		self.pg.mouse.move(x, y)
		self.mx, self.my = x, y

	def move_to(self, x, y, n):
		x0, y0 = self.mx, self.my
		for i in range(1, n + 1):
			t = i / n
			e = 2 * t * t if t < 0.5 else 1 - ((-2 * t + 2) ** 2) / 2
			self.jump(x0 + (x - x0) * e, y0 + (y - y0) * e)
			self.cap()

	def pulse(self, x, y):
		self.meta["clicks"].append({"i": len(self.meta["frames"]), "x": round(x, 1), "y": round(y, 1)})

	def click(self, x, y, **kwargs):
		self.pg.mouse.click(x, y, **kwargs)
		self.pulse(x, y)

	def dblclick(self, x, y):
		self.pg.mouse.dblclick(x, y)
		self.pulse(x, y)

	def hint(self, text):
		self.meta["keys"].append({"i": len(self.meta["frames"]), "text": text})

	def press(self, combo, label=None):
		self.pg.keyboard.press(combo)
		self.hint(label or "+".join(GLYPH.get(k, k) for k in combo.split("+")))

	def type_text(self, text, per_char=3):
		for ch in text:
			self.pg.keyboard.type(ch)
			self.hold(per_char)

	def box(self, selector):
		return self.pg.locator(selector).first.bounding_box()

	def center(self, target):
		b = self.box(target) if isinstance(target, str) else target
		return b["x"] + b["width"] / 2, b["y"] + b["height"] / 2

	def fit_zoom(self, boxes, margin=110, lo=1.0, hi=1.3):
		x0 = min(b["x"] for b in boxes)
		x1 = max(b["x"] + b["width"] for b in boxes)
		y0 = min(b["y"] for b in boxes)
		y1 = max(b["y"] + b["height"] for b in boxes)
		z = min(VIEWPORT[0] / (x1 - x0 + 2 * margin), VIEWPORT[1] / (y1 - y0 + 2 * margin))
		return max(lo, min(hi, z)), ((x0 + x1) / 2, (y0 + y1) / 2)

	def switch(self, page):
		self.pg = page

	def frames(self):
		return sum(f.get("repeat", 1) for f in self.meta["frames"])

	def save(self):
		(self.workdir / "meta.json").write_text(json.dumps(self.meta))
		print(f"captured {self.n} screenshots / {self.frames()} frames ({self.frames() / FPS:.1f} s)")


# fixture state


def ensure_folder(site):
	if not site.names("Builder Project Folder", folder_name=FOLDER):
		site.insert({"doctype": "Builder Project Folder", "folder_name": FOLDER})


def find_page(site, folder, title):
	return site.names("Builder Page", project_folder=folder, page_title=title)[0]


def copy_page(site, folder, title, thing, **values):
	"""Duplicate a group's page into Docs clips (its client scripts are cloned too) and return the name."""
	ensure_folder(site)
	doc = site.call("builder.api.duplicate_page", page_name=find_page(site, folder, title))
	detach_scripts(site, doc)
	slug = thing.lower().replace(" ", "-")
	site.set_value(
		"Builder Page",
		doc["name"],
		page_title=f"{FOLDER} {thing}",
		project_folder=FOLDER,
		route=f"docs-clips-{slug}",
		**values,
	)
	return doc["name"]


def detach_scripts(site, doc):
	"""duplicate_page copies each script's public_url, so the clone would rewrite and, on delete, remove the original's file."""
	for row in doc.get("client_scripts") or []:
		site.set_value("Builder Client Script", row["builder_script"], public_url="")


def script_file(site, name):
	url = site.call("frappe.client.get_value", doctype="Builder Client Script", filters={"name": name}, fieldname="public_url")
	return ((url or {}).get("public_url") or "").split("?")[0]


def owns_its_file(site, name):
	path = script_file(site, name)
	if not path:
		return False
	return not site.names("Builder Client Script", public_url=["like", f"{path}%"], name=["!=", name])


def cleanup(site):
	"""Delete every Docs clips page, the client scripts cloned for them, and the folder."""
	names = set(site.names("Builder Page", project_folder=FOLDER))
	names |= set(site.names("Builder Page", page_title=["like", f"{FOLDER}%"]))
	for name in names:
		doc = site.call("frappe.client.get", doctype="Builder Page", name=name)
		site.delete("Builder Page", name)
		for row in doc.get("client_scripts") or []:
			if owns_its_file(site, row["builder_script"]):
				site.delete("Builder Client Script", row["builder_script"])
			else:
				print(f"cleanup: kept {row['builder_script']}, its file is shared or missing")
	if site.names("Builder Project Folder", folder_name=FOLDER):
		site.call("builder.api.delete_folder", folder_name=FOLDER)
	print(f"cleanup: deleted {len(names)} scratch pages")


def open_page(page, name):
	page.goto(f"{SITE}/builder/page/{name}")
	page.wait_for_selector(".canvas [data-block-id]")
	settle(page, 2500)


def wait_for_site(timeout=120):
	"""A .py save anywhere in the app restarts the dev server; wait for it to answer."""
	import requests

	deadline = time.monotonic() + timeout
	while time.monotonic() < deadline:
		try:
			if requests.get(f"{SITE}/api/method/ping", timeout=3).ok:
				return
		except requests.RequestException:
			pass
		time.sleep(2)
	raise RuntimeError("site did not answer")


# render


def probe(path):
	out = subprocess.run(
		["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate", "-of", "json", str(path)],
		capture_output=True,
		text=True,
		check=True,
	)
	info = json.loads(out.stdout)
	stream = info["streams"][0]
	return float(info["format"]["duration"]), stream["width"], stream["height"], stream["r_frame_rate"]


def render(workdir, out, crf=18):
	"""Composite with two workers, raising the CRF until the clip fits under 4 MB."""
	for attempt in range(6):
		knobs = workdir / "knobs.json"
		knobs.write_text(json.dumps({"CRF": crf + 3 * attempt}))
		env = {**os.environ, "WORKERS": "2", "KNOBS_JSON": str(knobs)}
		subprocess.run([PYTHON, str(SKILL / "compositor.py"), str(workdir)], env=env, check=True, stdout=subprocess.DEVNULL)
		size = (workdir / "demo.mp4").stat().st_size
		if size <= MAX_BYTES:
			break
		print(f"CRF {crf + 3 * attempt}: {size / 1e6:.2f} MB, re-rendering")
	out.parent.mkdir(parents=True, exist_ok=True)
	shutil.move(str(workdir / "demo.mp4"), out)
	duration, width, height, rate = probe(out)
	print(f"{out.relative_to(DOCS.parent)}  {duration:.2f} s  {out.stat().st_size / 1e6:.2f} MB  {width}x{height}  {rate}")


def record(slug, section, storyline, setup=None, crf=18, keep_frames=False):
	"""Seed the fixture, run the storyline, clean up, render, and delete the frames."""
	os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", "/home/frappe/.cache/ms-playwright")
	wait_for_site()
	workdir = WORKROOT / slug
	site = Site()
	try:
		state = setup(site) if setup else None
		with sync_playwright() as p:
			browser = p.chromium.launch()
			context = browser.new_context(
				viewport={"width": VIEWPORT[0], "height": VIEWPORT[1]},
				device_scale_factor=1,
				color_scheme="light",
				timezone_id="Asia/Kolkata",
			)
			login(context)
			page = context.new_page()
			recorder = Recorder(page, workdir)
			storyline(recorder, state)
			recorder.save()
			browser.close()
	finally:
		cleanup(site)
	render(workdir, DOCS / section / "clips" / f"{slug}.mp4", crf)
	if not keep_frames:
		shutil.rmtree(workdir)
