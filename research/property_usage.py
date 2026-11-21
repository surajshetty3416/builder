"""Count which block properties are set, per block type, in Builder block JSON.

Read-only: it only parses JSON files you pass in. Prints a markdown report.

  python3 -I research/property_usage.py \
    --templates builder/builder/builder_block_template \
    --pages builder.test=/tmp/property-usage-local/builder.test.json \
    --pages hub.test=/tmp/property-usage-local/hub.test.json \
    --pages frappe.io=/tmp/property-usage-frappeio/a.txt,/tmp/property-usage-frappeio/b.txt \
    --rank-by frappe.io

A pages file is a JSON list of Builder Page docs (bench execute frappe.get_all output) or
{"documents": [...]} (the Frappe connector's list_documents output). Pages with empty
`blocks` fall back to `draft_blocks`.
"""

import argparse
import glob
import json
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from property_usage_panel import CONTROLLED_KEYS, CONTROLS, block_type, shown_controls  # noqa: E402
from property_usage_report import Report  # noqa: E402

TYPES = ["text", "container", "image", "link/button", "input", "video", "html", "svg", "other"]
INTERNAL_CLASSES = {"__text_block__"}


def main():
	args = parse_args()
	sources = []
	if args.templates:
		sources.append(Source("templates", load_templates(args.templates)))
	for spec in args.pages:
		label, paths = spec.split("=", 1)
		sources.append(Source(label, load_pages(paths.split(","))))
	print(Report(sources, TYPES, args.rank_by).render())


def parse_args():
	parser = argparse.ArgumentParser()
	parser.add_argument("--templates", help="builder_block_template directory")
	parser.add_argument("--pages", action="append", default=[], help="label=file[,file...]")
	parser.add_argument("--rank-by", default="frappe.io", help="source whose shares order the tables")
	return parser.parse_args()


class Source:
	"""All blocks of one corpus, counted per block type."""

	def __init__(self, label, pages):
		self.label = label
		self.pages = len(pages)
		self.blocks = 0
		self.roots = 0
		self.types = defaultdict(TypeUsage)
		self.components = TypeUsage()
		for roots in pages:
			for root in roots:
				self.visit(root, {}, False)

	def visit(self, block, parent_styles, inside_svg):
		self.blocks += 1
		styles = StyleMaps(block)
		if block.get("originalElement") == "body":
			self.roots += 1
		elif block.get("extendedFromComponent") or block.get("isChildOfComponent"):
			# instances only store overrides; the rest lives in the Builder Component
			self.components.add(block, styles, None)
		else:
			kind = block_type(block, inside_svg)
			self.types[kind].add(block, styles, shown_controls(block, parent_styles, styles.desktop))
		inside_svg = inside_svg or block.get("element") == "svg"
		for child in block.get("children") or []:
			if isinstance(child, dict):
				self.visit(child, styles.desktop, inside_svg)


class StyleMaps:
	"""A block's set style keys per breakpoint, with state keys (hover:color) split out."""

	def __init__(self, block):
		base = clean(block.get("baseStyles"))
		# the editor merges legacy rawStyles (kebab-case) into baseStyles on load
		for key, value in clean(block.get("rawStyles")).items():
			base[camel(key)] = value
		tablet, mobile = clean(block.get("tabletStyles")), clean(block.get("mobileStyles"))
		self.desktop = plain(base)
		self.tablet = plain(tablet)
		self.mobile = plain(mobile)
		self.states = {}
		for label, styles in (("desktop", base), ("tablet", tablet), ("mobile", mobile)):
			for key, value in styles.items():
				if ":" in key:
					self.states[f"{key}@{label}"] = value


class TypeUsage:
	"""Counts for one block type within one source."""

	def __init__(self):
		self.n = 0
		self.desktop = Counter()
		self.tablet = Counter()
		self.mobile = Counter()
		self.states = Counter()
		self.state_kinds = Counter()
		self.values = defaultdict(Counter)
		self.mobile_values = defaultdict(Counter)
		self.with_tablet = self.with_mobile = self.with_state = self.with_any_desktop = 0
		self.mobile_hide_only = 0
		self.shown = Counter()
		self.shown_and_set = Counter()
		self.non_style = Counter()
		self.uncontrolled = Counter()
		self.with_uncontrolled = 0

	def add(self, block, styles, shown):
		self.n += 1
		self.desktop.update(styles.desktop.keys())
		self.tablet.update(styles.tablet.keys())
		self.mobile.update(styles.mobile.keys())
		for key, value in styles.desktop.items():
			self.values[key][str(value)] += 1
		for key, value in styles.mobile.items():
			self.mobile_values[key][str(value)] += 1
		self.count_states(styles.states)
		self.with_any_desktop += bool(styles.desktop)
		self.with_tablet += bool(styles.tablet)
		self.with_mobile += bool(styles.mobile)
		self.mobile_hide_only += styles.mobile == {"display": "none"}
		self.non_style.update(non_style_keys(block))
		set_anywhere = set(styles.desktop) | set(styles.tablet) | set(styles.mobile)
		uncontrolled = set_anywhere - CONTROLLED_KEYS
		self.uncontrolled.update(uncontrolled)
		self.with_uncontrolled += bool(uncontrolled)
		for control in shown or []:
			self.shown[control] += 1
			if any(key in styles.desktop for key in CONTROLS[control]):
				self.shown_and_set[control] += 1

	def count_states(self, states):
		self.with_state += bool(states)
		self.states.update({key.split("@")[0] for key in states})
		self.state_kinds.update({key.split(":")[0] for key in states})


def non_style_keys(block):
	keys = {f"attr:{k}" for k, v in (block.get("attributes") or {}).items() if v not in (None, "")}
	if set(block.get("classes") or []) - INTERNAL_CLASSES:
		keys.add("classes")
	for field in ("visibilityCondition", "dataKey", "customAttributes", "dynamicValues", "blockName"):
		if block.get(field):
			keys.add(field)
	return keys


def load_templates(directory):
	pages = []
	for path in sorted(glob.glob(os.path.join(directory, "*", "*.json"))):
		with open(path) as f:
			block = parse(json.load(f).get("block"))
		pages.append(block if isinstance(block, list) else [block])
	return pages


def load_pages(paths):
	pages = []
	for path in paths:
		with open(path) as f:
			data = json.load(f)
		docs = data["documents"] if isinstance(data, dict) else data
		for doc in docs:
			blocks = parse(doc.get("blocks")) or parse(doc.get("draft_blocks")) or []
			pages.append(blocks if isinstance(blocks, list) else [blocks])
	return pages


def parse(value):
	if isinstance(value, str):
		return json.loads(value) if value.strip() else None
	return value


def clean(styles):
	return {k: v for k, v in (styles or {}).items() if v not in (None, "")}


def plain(styles):
	"""Drop state keys and editor bookkeeping such as __last_display (kept by hide-on-breakpoint)."""
	return {k: v for k, v in styles.items() if ":" not in k and not k.startswith("__")}


def camel(key):
	prefix, _, prop = key.rpartition(":")
	head, *rest = prop.split("-")
	prop = head + "".join(part[:1].upper() + part[1:] for part in rest)
	return f"{prefix}:{prop}" if prefix else prop


if __name__ == "__main__":
	main()
