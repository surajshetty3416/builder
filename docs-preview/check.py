"""Check every docs/*.md page against the definition of done in
.scratch/builder-docs/WRITER-BRIEF.md: no em or en dashes, working relative
links and images, complete front matter, a written word count, guides and
tutorials ending in FAQ, bold UI labels the product actually renders, and
the vocabulary in docs-preview/CONTEXT.md.

    python3 docs-preview/check.py [paths]

Exits 1 if any failure is found. Warnings (unwritten pages, word count,
vocabulary) are reported but do not fail the run.
"""

import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

DRAFT_STUB = ":::note[Draft]"
FAQ_HEADING = "## Frequently asked questions"

WORD_COUNT_MIN = 300
WORD_COUNT_MAX = 800

EM_DASH = "—"
EN_DASH = "–"

# Avoid-list words that are also common English words, or collide with a
# canonical term used elsewhere in the vocabulary, so whole-word matching
# would flag legitimate prose. Keyed lowercase, value is the reason.
SKIP_AVOID = {
	"copy": "ordinary word (\"the page is a copy\"), not always the Instance sense",
	"group": "collides with the canonical \"template group\"",
	"field": "ordinary word for an input box, not always the Data key/Prop sense",
	"section": "collides with the canonical Section (properties panel) term",
	"style": "collides with the canonical Style section label and the verb \"style\"",
	"variable": "ordinary programming word, not always the Design token/Prop sense",
	"context": "ordinary word (\"in this context\"), not always the Memory sense",
	"api": "ubiquitous initialism, not always the Provider sense",
	"app": "ordinary word, only the multi-word phrases (\"Builder app\") are meant",
	"notes": "ordinary word, not always the Bob Memory sense",
	"template": "collides with the canonical Template term itself",
	"tab": "collides with the canonical left panel tab and browser tab senses",
	"property": "collides with the canonical Property term itself",
	"component": "collides with the canonical Component term itself",
	"script": "the avoid entry is bare \"script\"; qualified forms (page script) are canonical",
	"active": "collides with the canonical On Active state name and the adjective",
	"box": "ordinary word for an input (\"search box\"), not always the Container sense",
	"screen": "ordinary word, also the Frappe apps screen, not always the Page sense",
	"the builder": "case-insensitive match can't tell it from the correctly capitalized product name \"the Builder ...\"",
	"reference": "collides with \"reference page\", the page kind defined in outline.json",
	"collection": "collides with the canonical Collection term itself",
	"index": "\\b matches inside \"z-index\", a real CSS property name used throughout Styling",
}


class Finding:
	def __init__(self, path, line, message, warning=False):
		self.path = path
		self.line = line
		self.message = message
		self.warning = warning

	def render(self):
		tag = "warning" if self.warning else "error"
		return f"{self.path}:{self.line}: {tag}: {self.message}"


def line_of(text, index):
	return text.count("\n", 0, index) + 1


def strip_quotes(value):
	value = value.strip()
	if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
		return value[1:-1]
	return value


def parse_front_matter(text):
	match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
	if not match:
		return {}, text, ""
	raw, body = match.group(1), match.group(2)
	fields = {}
	for line in raw.splitlines():
		field_match = re.match(r"^(\w+):\s*(.*)$", line)
		if field_match:
			fields[field_match.group(1)] = strip_quotes(field_match.group(2))
	return fields, body, raw


def is_generated(front_matter):
	return front_matter.get("generated", "").lower() == "true"


def is_written(text):
	return DRAFT_STUB not in text


def find_dashes(path, text):
	findings = []
	for match in re.finditer(f"[{EM_DASH}{EN_DASH}]", text):
		findings.append(Finding(path, line_of(text, match.start()), "em dash or en dash character, rewrite with a comma, colon or full stop"))
	return findings


IMAGE_PATTERN = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
LINK_PATTERN = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")


def is_relative_target(target):
	return not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) and not target.startswith("#")


def find_broken_links(path, text):
	findings = []
	for match in LINK_PATTERN.finditer(text):
		target = match.group(2).strip()
		if not target.endswith(".md") and ".md#" not in target:
			continue
		if not is_relative_target(target):
			continue
		file_part = target.split("#", 1)[0]
		resolved = (path.parent / file_part).resolve()
		if not resolved.exists():
			findings.append(Finding(path, line_of(text, match.start()), f"link target does not exist: {target}"))
	for match in IMAGE_PATTERN.finditer(text):
		target = match.group(2).strip()
		if not is_relative_target(target):
			continue
		resolved = (path.parent / target).resolve()
		if not resolved.exists():
			findings.append(Finding(path, line_of(text, match.start()), f"image does not exist: {target}"))
	return findings


def check_front_matter(path, front_matter, has_front_matter):
	findings = []
	if path.name == "index.md":
		return findings
	if not has_front_matter:
		findings.append(Finding(path, 1, "missing front matter"))
		return findings
	for field in ("title", "slug", "sidebar_position"):
		if field not in front_matter:
			findings.append(Finding(path, 1, f"front matter missing '{field}'"))
	slug = front_matter.get("slug")
	if slug is not None and slug != path.stem:
		findings.append(Finding(path, 1, f"slug '{slug}' does not match filename '{path.stem}'"))
	return findings


def word_count_findings(path, front_matter, body):
	if path.name == "index.md":
		return []
	if is_generated(front_matter):
		return []
	if path.parent.name == "help":
		return []
	count = len(body.split())
	if count < WORD_COUNT_MIN or count > WORD_COUNT_MAX:
		return [Finding(path, 1, f"word count {count} outside {WORD_COUNT_MIN}-{WORD_COUNT_MAX}", warning=True)]
	return []


def load_outline_kinds():
	outline = json.loads((ROOT / "docs-preview" / "outline.json").read_text())
	kinds = {}
	for section in outline["sections"]:
		for page in section["pages"]:
			kinds[(section["dir"], page["slug"])] = page["kind"]
	return kinds


def check_faq_section(path, body, kinds):
	kind = kinds.get((path.parent.name, path.stem))
	if kind is None:
		return []
	has_faq = re.search(f"^{re.escape(FAQ_HEADING)}\\s*$", body, re.M) is not None
	if kind in ("guide", "tutorial") and not has_faq:
		return [Finding(path, 1, f"{kind} is missing a '## Frequently asked questions' section")]
	if kind == "explanation" and has_faq:
		return [Finding(path, 1, "explanation pages end with 'Where to go next', not an FAQ section")]
	return []


def faq_span(body):
	heading = re.search(f"^{re.escape(FAQ_HEADING)}\\s*$", body, re.M)
	if not heading:
		return None
	next_heading = re.search(r"^## ", body[heading.end():], re.M)
	end = heading.end() + (next_heading.start() if next_heading else len(body) - heading.end())
	return heading.start(), end


BOLD_PATTERN = re.compile(r"\*\*([^*\n]+)\*\*")


def call_labels(text):
	pattern = re.compile(r"""__\(\s*(['"])((?:(?!\1).)*)\1""")
	return [m.group(2) for m in pattern.finditer(text)]


def object_property_labels(text):
	pattern = re.compile(r"""\blabel:\s*(['"])((?:(?!\1).)*)\1""")
	return [m.group(2) for m in pattern.finditer(text)]


def bound_attr_labels(text):
	# Only a fully literal bound value counts, e.g. :label="'Publish'"; an
	# expression like :label="isEdit ? 'A' : 'B'" is skipped on purpose.
	dq = re.compile(r""":(?:label|title)="'((?:[^'\\]|\\.)*)'\"""")
	sq = re.compile(r""":(?:label|title)='"((?:[^"\\]|\\.)*)"'""")
	return [m.group(1) for m in dq.finditer(text)] + [m.group(1) for m in sq.finditer(text)]


def static_attr_labels(text):
	pattern = re.compile(r"""\btitle=(['"])((?:(?!\1).)*)\1""")
	labels = []
	for m in pattern.finditer(text):
		value = m.group(2)
		if "{{" not in value and "${" not in value:
			labels.append(value)
	return labels


def doctype_labels():
	labels = []
	for file_path in glob.glob(str(ROOT / "builder" / "builder" / "doctype" / "*" / "*.json")):
		try:
			data = json.loads(Path(file_path).read_text())
		except (OSError, json.JSONDecodeError):
			continue
		labels.extend(collect_json_labels(data))
	return labels


def collect_json_labels(node):
	labels = []
	if isinstance(node, dict):
		if isinstance(node.get("label"), str):
			labels.append(node["label"])
		for value in node.values():
			labels.extend(collect_json_labels(value))
	elif isinstance(node, list):
		for item in node:
			labels.extend(collect_json_labels(item))
	return labels


def load_allowlist():
	allowlist_path = ROOT / "docs-preview" / "labels-allowlist.txt"
	if not allowlist_path.exists():
		return set()
	labels = set()
	for line in allowlist_path.read_text().splitlines():
		line = line.strip()
		if line and not line.startswith("#"):
			labels.add(line)
	return labels


def build_label_set():
	labels = set(load_allowlist())
	source_files = glob.glob(str(ROOT / "frontend" / "src" / "**" / "*.vue"), recursive=True)
	source_files += glob.glob(str(ROOT / "frontend" / "src" / "**" / "*.ts"), recursive=True)
	for file_path in source_files:
		text = Path(file_path).read_text(encoding="utf-8", errors="ignore")
		labels.update(call_labels(text))
		labels.update(object_property_labels(text))
		labels.update(bound_attr_labels(text))
		labels.update(static_attr_labels(text))
	labels.update(doctype_labels())
	return {label.strip() for label in labels if label.strip()}


def check_bold_labels(path, body, label_set, line_offset):
	findings = []
	span = faq_span(body)
	for match in BOLD_PATTERN.finditer(body):
		bold = match.group(1).replace("\\<", "<").replace("\\>", ">")
		if bold.strip().endswith("?"):
			continue
		if span and span[0] <= match.start() < span[1]:
			continue
		if bold in label_set:
			continue
		findings.append(Finding(path, line_offset + line_of(body, match.start()), f"bold text '{bold}' is not a string the product renders (fix the copy or extend docs-preview/labels-allowlist.txt)"))
	return findings


def parse_avoid_terms(context_text):
	terms = []
	current_term = None
	for line in context_text.splitlines():
		stripped = line.strip()
		heading_match = re.match(r"^\*\*(.+)\*\*:$", stripped)
		if heading_match:
			current_term = heading_match.group(1)
			continue
		avoid_match = re.match(r"^_Avoid_:\s*(.+)$", stripped)
		if avoid_match and current_term:
			for phrase in split_avoid_list(avoid_match.group(1)):
				terms.append((phrase, current_term))
	return terms


def split_avoid_list(text):
	phrases = []
	depth = 0
	current = ""
	for char in text:
		if char == "(":
			depth += 1
		elif char == ")":
			depth -= 1
		if char == "," and depth == 0:
			phrases.append(current)
			current = ""
		else:
			current += char
	phrases.append(current)
	cleaned = []
	for phrase in phrases:
		phrase = re.sub(r"\s*\([^)]*\)\s*", " ", phrase).strip()
		if phrase:
			cleaned.append(phrase)
	return cleaned


def blank(text):
	# Same-length blanks so match offsets still line up with the original
	# body text; keep newlines so line numbers stay correct.
	return "".join(ch if ch == "\n" else " " for ch in text)


def blank_out(match):
	return blank(match.group(0))


def strip_code(text):
	text = re.sub(r"```.*?```", blank_out, text, flags=re.S)
	text = re.sub(r"`[^`]*`", blank_out, text)
	text = re.sub(r"<[a-z][^>]*>", blank_out, text)
	return text


def strip_link_targets(text):
	# A slug like "index" or "template" inside a link target such as
	# (../code/index.md) is a filename, not prose, so blank it out too.
	return re.sub(r"(!?\[[^\]]*\])\(([^)]+)\)", lambda m: m.group(1) + "(" + blank(m.group(2)) + ")", text)


def load_avoid_terms():
	context_text = (ROOT / "docs-preview" / "CONTEXT.md").read_text()
	terms = parse_avoid_terms(context_text)
	canonical_names = {canonical.lower() for _, canonical in terms}
	return [
		(phrase, canonical)
		for phrase, canonical in terms
		if phrase.lower() not in SKIP_AVOID and phrase.lower() not in canonical_names
	]


def check_vocabulary(path, body, avoid_terms, line_offset):
	# Group by (phrase, position) so one occurrence of a phrase that is
	# avoided under several headings reports once, with every alternative.
	hits = {}
	searchable = strip_link_targets(strip_code(body))
	for phrase, canonical in avoid_terms:
		pattern = re.compile(r"\b" + re.escape(phrase) + r"\b", re.I)
		for match in pattern.finditer(searchable):
			key = (match.start(), phrase.lower())
			hits.setdefault(key, {"phrase": phrase, "canonicals": [], "start": match.start()})
			if canonical not in hits[key]["canonicals"]:
				hits[key]["canonicals"].append(canonical)
	findings = []
	for hit in hits.values():
		alternatives = " or ".join(f"'{c}'" for c in hit["canonicals"])
		message = f"avoid '{hit['phrase']}', use {alternatives}"
		findings.append(Finding(path, line_offset + line_of(body, hit["start"]), message, warning=True))
	return findings


def check_page(path, kinds, label_set, avoid_terms):
	text = path.read_text(encoding="utf-8")
	front_matter, body, raw_front_matter = parse_front_matter(text)
	has_front_matter = bool(raw_front_matter) or text.startswith("---\n")
	line_offset = line_of(text, len(text) - len(body)) - 1

	findings = find_dashes(path, text)
	findings += find_broken_links(path, text)
	findings += check_front_matter(path, front_matter, has_front_matter)

	if not is_written(text):
		findings.append(Finding(path, 1, "page is unwritten (still has the Draft stub)", warning=True))
		return findings

	findings += word_count_findings(path, front_matter, body)
	findings += check_faq_section(path, body, kinds)
	if path.name != "glossary.md":  # the glossary bolds terms, not labels
		findings += check_bold_labels(path, body, label_set, line_offset)
	findings += check_vocabulary(path, body, avoid_terms, line_offset)
	return findings


def collect_paths(args):
	if not args:
		return sorted(DOCS.rglob("*.md"))
	paths = []
	for arg in args:
		candidate = Path(arg)
		if candidate.is_dir():
			paths.extend(sorted(candidate.rglob("*.md")))
		else:
			paths.append(candidate)
	return paths


def main():
	paths = collect_paths(sys.argv[1:])
	kinds = load_outline_kinds()
	label_set = build_label_set()
	avoid_terms = load_avoid_terms()

	all_findings = []
	for path in paths:
		if not path.exists():
			all_findings.append(Finding(path, 1, "file does not exist"))
			continue
		all_findings.extend(check_page(path, kinds, label_set, avoid_terms))

	for finding in all_findings:
		print(finding.render())

	failures = [f for f in all_findings if not f.warning]
	warnings = [f for f in all_findings if f.warning]
	unwritten = [f for f in warnings if "unwritten" in f.message]
	print(f"{len(paths)} pages checked, {len(unwritten)} unwritten, {len(warnings) - len(unwritten)} other warnings, {len(failures)} failures")

	return 1 if failures else 0


if __name__ == "__main__":
	sys.exit(main())
