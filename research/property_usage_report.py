"""Markdown tables for property_usage.py."""

from collections import Counter

TOP_KEYS = 20
MIN_RANK_BLOCKS = 30
RARE = 0.02


class Report:
	def __init__(self, sources, types, rank_by):
		self.sources = sources
		self.types = types
		self.rank_by = next((s for s in sources if s.label == rank_by), sources[-1])

	def render(self):
		parts = [self.corpus(), self.overrides_overview(), self.control_summary()]
		for kind in self.types:
			if kind not in ("svg", "other"):
				parts.append(self.type_section(kind))
		parts += [self.state_section(), self.component_section(), self.other_section()]
		return "\n\n".join(parts)

	def corpus(self):
		head = ["source", "pages", "blocks", "root", "component-derived"] + self.types
		rows = []
		for s in self.sources:
			rows.append([s.label, s.pages, s.blocks, s.roots, s.components.n] + [s.types[t].n for t in self.types])
		return "### Corpus\n\n" + table(head, rows)

	def overrides_overview(self):
		head = ["type"] + [f"{s.label}: N / tablet / mobile / state" for s in self.sources]
		rows = []
		for kind in self.types:
			row = [kind]
			for s in self.sources:
				u = s.types[kind]
				row.append(f"{u.n} / {pct(u.with_tablet, u.n)} / {pct(u.with_mobile, u.n)} / {pct(u.with_state, u.n)}")
			rows.append(row)
		row = ["**all of the above but svg/other**"]
		for s in self.sources:
			used = [s.types[k] for k in self.types if k not in ("svg", "other")]
			n = sum(u.n for u in used)
			counts = [sum(getattr(u, f) for u in used) for f in ("with_tablet", "with_mobile", "with_state")]
			row.append(f"{n} / " + " / ".join(pct(c, n) for c in counts))
		rows.append(row)
		title = "### Share of blocks with any tablet, mobile or state override\n\n"
		return title + table(head, rows)

	def control_summary(self):
		"""Every panel control, all detailed types together: set / shown, per source."""
		kinds = [k for k in self.types if k not in ("svg", "other")]
		totals = {}
		for s in self.sources:
			shown, set_ = Counter(), Counter()
			for kind in kinds:
				shown.update(s.types[kind].shown)
				set_.update(s.types[kind].shown_and_set)
			totals[s.label] = (shown, set_)
		ranked_shown, ranked_set = totals[self.rank_by.label]
		order = sorted(ranked_shown, key=lambda c: (-share(ranked_set[c], ranked_shown[c]), c))
		head = ["panel control"] + [s.label for s in self.sources]
		rows = []
		for control in order:
			rows.append([control] + [pct(totals[s.label][1][control], totals[s.label][0][control]) for s in self.sources])
		title = "### All types: share of blocks showing a control that set it (desktop)\n\n"
		return title + table(head, rows)

	def type_section(self, kind):
		ranker = self.ranker(kind)
		lines = [f"### {kind}", "", f"Ranked by **{ranker.label}**.", ""]
		lines += [self.top_keys(kind, ranker), "", self.controls(kind, ranker), "", self.breakpoint_keys(kind)]
		lines += ["", self.more_styles(kind, ranker), "", self.non_style(kind, ranker)]
		return "\n".join(lines)

	def ranker(self, kind):
		if self.rank_by.types[kind].n >= MIN_RANK_BLOCKS:
			return self.rank_by
		return Pooled(self.sources, kind)

	def top_keys(self, kind, ranker):
		usage = ranker.types[kind]
		others = [s for s in self.sources if s is not ranker]
		head = ["property", f"{ranker.label} desktop", "tablet", "mobile", "top value"] + [s.label for s in others]
		rows = []
		for key, count in usage.desktop.most_common(TOP_KEYS):
			value, value_count = usage.values[key].most_common(1)[0]
			row = [f"`{key}`", pct(count, usage.n), pct(usage.tablet[key], usage.n), pct(usage.mobile[key], usage.n)]
			row.append(f"`{value[:28]}` ({pct(value_count, count)})")
			row += [pct(s.types[kind].desktop[key], s.types[kind].n) for s in others]
			rows.append(row)
		return f"Top desktop properties (share of {usage.n} blocks):\n\n" + table(head, rows)

	def controls(self, kind, ranker):
		"""Controls on at least half the blocks count as default; the rest only appear conditionally."""
		usage = ranker.types[kind]
		head = ["panel control", "shown on"] + [s.label for s in self.sources]
		default = [c for c in usage.shown if share(usage.shown[c], usage.n) >= 0.5]
		order = sorted(default, key=lambda c: (-share(usage.shown_and_set[c], usage.shown[c]), c))
		rows = []
		for control in order:
			mark = "**<2%**" if share(usage.shown_and_set[control], usage.shown[control]) < RARE else ""
			row = [f"{control} {mark}".strip(), pct(usage.shown[control], usage.n)]
			for s in self.sources:
				u = s.types[kind]
				row.append(pct(u.shown_and_set[control], u.shown[control]) if u.shown[control] else "-")
			rows.append(row)
		conditional = sorted(set(usage.shown) - set(default))
		note = ", ".join(
			f"{c} (shown on {pct(usage.shown[c], usage.n)}, set on {pct(usage.shown_and_set[c], usage.shown[c])} of those)"
			for c in conditional
		)
		intro = "Panel controls shown by default: share of blocks showing the control that set it (desktop):\n\n"
		return intro + table(head, rows) + (f"\n\nConditional controls ({ranker.label}): {note}" if note else "")

	def breakpoint_keys(self, kind):
		lines = ["Most common tablet / mobile overrides:", ""]
		for s in self.sources:
			u = s.types[kind]
			if u.n:
				mobile = ", ".join(
					f"`{k}` {pct(c, u.n)} (`{u.mobile_values[k].most_common(1)[0][0][:16]}` {pct(u.mobile_values[k].most_common(1)[0][1], c)})"
					for k, c in u.mobile.most_common(5)
				) or "none"
				hide = pct(u.mobile_hide_only, u.with_mobile)
				lines.append(f"- {s.label}: tablet {top(u.tablet, u.n)}; mobile {mobile}; hide-only (display:none) {hide} of mobile overrides")
		return "\n".join(lines)

	def more_styles(self, kind, ranker):
		usage = ranker.types[kind]
		share_text = pct(usage.with_uncontrolled, usage.n)
		return f"Set keys with no dedicated control, so only in More Styles ({ranker.label}, {share_text} of blocks have one): " + top(usage.uncontrolled, usage.n, 8)

	def non_style(self, kind, ranker):
		usage = ranker.types[kind]
		return f"Non-style fields set ({ranker.label}): " + top(usage.non_style, usage.n, 8)

	def state_section(self):
		head = ["source", "blocks with a state override", "by state", "top state keys"]
		rows = []
		for s in self.sources:
			states, kinds, n = Counter(), Counter(), 0
			for u in list(s.types.values()) + [s.components]:
				states += u.states
				kinds += u.state_kinds
				n += u.with_state
			total = s.blocks - s.roots
			rows.append([s.label, f"{n} ({pct(n, total)})", fmt(kinds), fmt(states, 8)])
		return "### State overrides (all types)\n\n" + table(head, rows)

	def component_section(self):
		head = ["source", "component-derived blocks", "with desktop override", "tablet", "mobile", "top overridden keys"]
		rows = []
		for s in self.sources:
			u = s.components
			rows.append([
				s.label, u.n, pct(u.with_any_desktop, u.n), pct(u.with_tablet, u.n), pct(u.with_mobile, u.n),
				top(u.desktop, u.n, 8),
			])
		return "### Component instances (overrides only)\n\n" + table(head, rows)

	def other_section(self):
		lines = ["### svg / other (not detailed)", ""]
		for s in self.sources:
			lines.append(f"- {s.label}: svg {s.types['svg'].n}, other {s.types['other'].n}")
		return "\n".join(lines)


class Pooled:
	"""All sources added together, for types the ranking source barely has."""

	def __init__(self, sources, kind):
		from property_usage import TypeUsage

		self.label = "all sources pooled"
		merged = TypeUsage()
		for s in sources:
			u = s.types[kind]
			merged.n += u.n
			merged.with_uncontrolled += u.with_uncontrolled
			for field in ("desktop", "tablet", "mobile", "shown", "shown_and_set", "non_style", "uncontrolled"):
				getattr(merged, field).update(getattr(u, field))
			for key, values in u.values.items():
				merged.values[key].update(values)
			for key, values in u.mobile_values.items():
				merged.mobile_values[key].update(values)
		self.types = {kind: merged}


def table(head, rows):
	lines = ["| " + " | ".join(map(str, head)) + " |", "|" + "---|" * len(head)]
	lines += ["| " + " | ".join(map(str, row)) + " |" for row in rows]
	return "\n".join(lines)


def top(counter, n, limit=5):
	items = counter.most_common(limit)
	return ", ".join(f"`{k}` {pct(c, n)}" for k, c in items) or "none"


def fmt(counter, limit=None):
	return ", ".join(f"`{k}` {c}" for k, c in counter.most_common(limit)) or "none"


def share(count, n):
	return count / n if n else 0


def pct(count, n):
	if not n:
		return "-"
	if not count:
		return "0"
	value = 100 * count / n
	if value < 0.1:
		return "<0.1%"
	return f"{value:.0f}%" if value >= 10 else f"{value:.1f}%"
