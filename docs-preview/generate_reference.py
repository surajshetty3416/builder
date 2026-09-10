#!/usr/bin/env python3
"""Regenerate the generated reference pages under docs/ from the Builder source.

Run: python3 docs-preview/generate_reference.py
Check without writing (exit 1 when a page would change): python3 docs-preview/generate_reference.py --check
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "frontend" / "src"
APP = ROOT / "builder"
FRAPPE = ROOT.parent / "frappe" / "frappe"
DOCS = ROOT / "docs"

warnings = []
drifted = []
check_mode = False


def warn(message):
    warnings.append(message)


def read(path):
    return path.read_text()


# ---------- source scanning ----------

def skip_string(text, i):
    quote = text[i]
    i += 1
    while i < len(text) and text[i] != quote:
        i += 2 if text[i] == "\\" else 1
    return i + 1


def skip_line(text, i):
    end = text.find("\n", i)
    return len(text) if end < 0 else end


def code_chars(text, comments="js"):
    """Yield (index, char) for every character outside strings and comments."""
    i = 0
    while i < len(text):
        ch = text[i]
        if ch in "\"'`":
            i = skip_string(text, i)
        elif (comments == "js" and text.startswith("//", i)) or (comments == "py" and ch == "#"):
            i = skip_line(text, i)
        elif comments == "js" and text.startswith("/*", i):
            i = text.find("*/", i) + 2
        else:
            yield i, ch
            i += 1


def spans(text, opener="{", closer="}", comments="js"):
    """(start, end) of each top-level opener..closer span."""
    depth, start = 0, 0
    for i, ch in code_chars(text, comments):
        if ch == opener:
            if depth == 0:
                start = i
            depth += 1
        elif ch == closer and depth:
            depth -= 1
            if depth == 0:
                yield start, i + 1


def block_after(text, marker, opener="{", closer="}", comments="js"):
    """The first opener..closer span that follows marker, braces included."""
    at = text.find(marker)
    if at < 0:
        warn(f"marker not found: {marker}")
        return ""
    at += len(marker)
    for start, end in spans(text[at:], opener, closer, comments):
        return text[at + start:at + end]
    return ""


def blocks_after_each(text, marker):
    """One object literal per occurrence of marker, such as every commands.register({...})."""
    out = []
    at = text.find(marker)
    while at >= 0:
        out.append(block_after(text[at:], marker))
        at = text.find(marker, at + len(marker))
    return out


def strip_comment_lines(text, comments):
    lead = "//" if comments == "js" else "#"
    return "\n".join(line for line in text.split("\n") if not line.strip().startswith(lead))


def split_top_level(text, comments="js"):
    """Split on commas outside strings, brackets and comments."""
    parts, depth, last = [], 0, 0
    for i, ch in code_chars(text, comments):
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(text[last:i])
            last = i + 1
    parts.append(text[last:])
    cleaned = [strip_comment_lines(part, comments).strip() for part in parts]
    return [part for part in cleaned if part]


def fields(obj, comments="js"):
    """Top-level `key: value` (js) or `key=value` (py) entries of a literal, values kept as source."""
    inner = obj.strip()[1:-1]
    sep = "=" if comments == "py" else ":"
    out = {}
    for part in split_top_level(inner, comments):
        key, found, value = part.partition(sep)
        if found and re.fullmatch(r"[A-Za-z_$][\w$]*", key.strip()):
            out[key.strip()] = value.strip()
    return out


STRING = r'"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\''


def unescape(value):
    return value.replace('\\"', '"').replace("\\'", "'").replace("\\\\", "\\")


def translated(raw):
    """Strings passed to __() in raw, falling back to any string literal."""
    found = re.findall(r"__\(\s*(?:" + STRING + ")", raw)
    if not found:
        found = re.findall(STRING, raw)
    return [unescape(a or b) for a, b in found]


def text_of(raw):
    return " / ".join(translated(raw))


def is_true(raw):
    return raw.strip() == "true"


def returned_object(raw):
    """The object a getProps arrow returns, for both `() => ({...})` and `() => { return {...}; }`."""
    for start, end in spans(raw):
        body = raw[start:end]
        if body[1:].lstrip().startswith("return"):
            return block_after(body, "return")
        return body
    return "{}"


# ---------- output ----------

def table(headers, rows):
    def cell(value):
        return str(value).replace("|", "\\|").replace("\n", " ")

    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def heading(title):
    return f"## {title}"


def front_matter(path):
    lines = read(path).split("\n")
    end = lines.index("---", 1)
    keep = [line for line in lines[1:end] if not line.startswith("generated:")]
    return "\n".join(["---", *keep, "generated: true", "---"])


def write_page(relative, intro, parts):
    path = DOCS / relative
    content = "\n\n".join([front_matter(path), intro, *[part for part in parts if part]]) + "\n"
    if "\u2014" in content or "\u2013" in content:
        raise SystemExit(f"{relative}: em or en dash in output")
    if check_mode:
        if path.read_text() != content:
            drifted.append(relative)
        return
    path.write_text(content)
    print(f"wrote {relative}")


def guarded(text, rows):
    """Keep a row only while its marker still exists in the source, so a removed feature drops out."""
    kept = []
    for marker, row in rows:
        if marker in text:
            kept.append(row)
        else:
            warn(f"marker gone: {marker}")
    return kept


# ---------- keyboard shortcuts ----------

KEY_NAMES = {
    " ": "Space",
    "escape": "Esc",
    "backspace": "Backspace",
    "delete": "Delete",
    "enter": "Enter",
    "arrowup": "Up arrow",
    "arrowdown": "Down arrow",
    "arrowleft": "Left arrow",
    "arrowright": "Right arrow",
}

SHORTCUT_WHEN = {
    "!blockController.isBlockSelected()": "No block is selected",
    'canvasStore.editingMode !== "page"': "While a component is open for editing",
    "isBuilderRoute": "",
    "treeActive": "The dashboard shows the page tree",
    'router.currentRoute.value.name === "preview"': "On the preview screen",
}

GROUP_ORDER = ["General", "Tools", "Canvas", "Edit", "View", "Dashboard", "Page Tree", "Navigation"]


def key_label(key, ctrl, shift, alt):
    parts = [name for flag, name in ((ctrl, "Ctrl"), (shift, "Shift"), (alt, "Alt")) if flag]
    parts.append(KEY_NAMES.get(key.lower(), key.upper() if len(key) == 1 else key))
    return "+".join(parts)


def shortcut_when(raw, where):
    if not raw:
        return ""
    body = re.sub(r"^\(\)\s*=>\s*", "", re.sub(r"\s+", " ", raw.strip()))
    if body in SHORTCUT_WHEN:
        return SHORTCUT_WHEN[body]
    warn(f"{where}: shortcut condition not translated: {body}")
    return ""


def shortcut_from(entry, group, description, where):
    return {
        "key": unescape(re.search(STRING, entry["key"]).group(1) or ""),
        "ctrl": is_true(entry.get("ctrl", "")),
        "shift": is_true(entry.get("shift", "")),
        "alt": is_true(entry.get("alt", "")),
        "group": group or "General",
        "description": description,
        "when": shortcut_when(entry.get("condition", ""), where),
    }


def shortcut_objects(text):
    """Every object literal passed to useShortcut() in text."""
    out = []
    at = text.find("useShortcut(")
    while at >= 0:
        argument = block_after(text[at:], "useShortcut", "(", ")")
        out += [argument[s:e] for s, e in spans(argument)]
        at = text.find("useShortcut(", at + 1)
    return out


def registered_shortcuts(path):
    text = read(path)
    out = []
    for obj in shortcut_objects(text):
        entry = fields(obj)
        if "key" not in entry:
            continue
        out.append(shortcut_from(entry, text_of(entry.get("group", "")), text_of(entry["description"]), path.name))
    return out


def command_objects():
    out = []
    for path in (SRC / "components/Commands/index.ts", SRC / "components/BuilderCommandPalette.vue"):
        out += [(fields(obj), path.name) for obj in blocks_after_each(read(path), "commands.register(")]
    return out


def command_shortcuts():
    out = []
    for command, where in command_objects():
        if "keys" not in command:
            continue
        keys = fields(command["keys"])
        keys.setdefault("condition", command.get("condition", ""))
        out.append(shortcut_from(keys, text_of(command["group"]), text_of(keys["description"]), where))
    return out


def left_panel_shortcuts():
    panel = read(SRC / "components/BuilderLeftPanel.vue")
    if "Show ${tab.label} Panel" not in panel:
        warn("BuilderLeftPanel.vue no longer labels tab shortcuts as Show <label> Panel")
    out = []
    for obj in blocks_after_each(read(SRC / "components/LeftPanelTabs/index.ts"), "leftPanelTabs.register("):
        tab = fields(obj)
        if "shortcut" not in tab:
            continue
        label = text_of(tab["label"])
        out.append(shortcut_from(fields(tab["shortcut"]), "View", f"Show {label} Panel", "LeftPanelTabs"))
    return out


def clipboard_shortcuts():
    events = read(SRC / "utils/useBuilderEvents.ts")
    rows = guarded(events, [
        ('useEventListener(document, "copy"', ("c", "Copy selected blocks")),
        ('useEventListener(document, "cut"', ("x", "Cut selected blocks")),
        ('useEventListener(document, "paste"', ("v", "Paste copied blocks, or an image from the clipboard")),
    ])
    return [
        {"key": key, "ctrl": True, "shift": False, "alt": False, "group": "Edit", "description": text, "when": ""}
        for key, text in rows
    ]


def merged_shortcuts(shortcuts):
    """Same group, description and modifiers collapse into one row, as the shortcuts dialog does."""
    merged = {}
    for item in shortcuts:
        identity = (item["group"], item["description"], item["ctrl"], item["shift"], item["alt"])
        if identity in merged:
            merged[identity]["keys"].append(item["key"])
        else:
            merged[identity] = {**item, "keys": [item["key"]]}
    return list(merged.values())


def shortcut_rows(items):
    return [
        (" or ".join(key_label(k, i["ctrl"], i["shift"], i["alt"]) for k in i["keys"]), i["description"], i["when"])
        for i in items
    ]


def build_keyboard_shortcuts():
    shortcuts = command_shortcuts()
    for name in ("utils/useBuilderEvents.ts", "pages/PageBuilder.vue", "components/BuilderCommandPalette.vue",
                 "components/DashboardContent.vue", "components/RouteTreeView.vue", "pages/PagePreview.vue"):
        shortcuts += registered_shortcuts(SRC / name)
    shortcuts += left_panel_shortcuts() + clipboard_shortcuts()
    items = merged_shortcuts(shortcuts)
    groups = GROUP_ORDER + sorted({i["group"] for i in items} - set(GROUP_ORDER))
    parts = []
    for group in groups:
        rows = shortcut_rows([i for i in items if i["group"] == group])
        if rows:
            parts += [heading(group), table(["Keys", "Action", "When"], rows)]
    write_page(
        "canvas-and-blocks/keyboard-shortcuts.md",
        "This page lists every keyboard shortcut Builder registers, grouped as the Keyboard Shortcuts dialog "
        "groups them, with Cmd standing in for Ctrl on macOS.",
        parts,
    )
    return sum(len(i["keys"]) for i in items)


# ---------- command palette ----------

def command_notes(command):
    notes = []
    if "openStep" in command.get("action", ""):
        step = fields(block_after(command["action"], "openStep"))
        notes.append(f"Opens the {text_of(step['label'])} step. {text_of(step['hint'])}.")
    if command["title"].startswith("()"):
        notes.append("Label reflects the current state.")
    if "condition" not in command:
        notes.append("Also available on the dashboard.")
    return " ".join(notes)


def command_shortcut(command):
    if "keys" not in command:
        return ""
    keys = fields(command["keys"])
    key = unescape(re.search(STRING, keys["key"]).group(1) or "")
    return key_label(key, is_true(keys.get("ctrl", "")), is_true(keys.get("shift", "")), is_true(keys.get("alt", "")))


def place(order, command):
    """Mirror createRegistry: before and after anchor a name, otherwise registration order."""
    name = text_of(command["name"])
    if "before" in command:
        anchor = order.index(text_of(command["before"])) if text_of(command["before"]) in order else 0
        order.insert(anchor, name)
    elif "after" in command:
        anchor = text_of(command["after"])
        order.insert(order.index(anchor) + 1 if anchor in order else len(order), name)
    else:
        order.append(name)


def palette_commands():
    commands, order = {}, []
    for command, where in command_objects():
        if "title" not in command:
            warn(f"{where}: command without a title ({command.get('name')})")
        if command.get("inPalette", "").strip() == "false":
            continue
        commands[text_of(command["name"])] = command
        place(order, command)
    return [commands[name] for name in order]


def settings_rows():
    text = read(SRC / "components/Settings/index.ts")
    panes = block_after(text, "SettingsPane[] =", "[", "]")
    rows = []
    for obj in [panes[s:e] for s, e in spans(panes)]:
        pane = fields(obj)
        if is_true(pane.get("disabled", "")):
            continue
        note = ""
        if "condition" in pane:
            note = "Frappe Cloud sites and developer mode only" if "is_fc_site" in pane["condition"] else ""
            if not note:
                warn(f"Settings/index.ts: pane condition not translated: {pane['condition']}")
        rows.append((text_of(pane["title"]), text_of(pane["group"]), note))
    return rows


def build_command_palette():
    palette = read(SRC / "components/BuilderCommandPalette.vue")
    opener = fields(block_after(palette, "useShortcut("))
    open_key = key_label(unescape(re.search(STRING, opener["key"]).group(1)), is_true(opener.get("ctrl", "")), False, False)
    groups = translated(block_after(palette, "const groupDefs", "[", "]"))
    commands = palette_commands()
    parts = []
    for group in groups:
        rows = [(text_of(c["title"]), command_shortcut(c), command_notes(c)) for c in commands if text_of(c["group"]) == group]
        if rows:
            parts += [heading(group), table(["Command", "Shortcut", "Notes"], rows)]
    parts += [heading("Settings"), table(["Setting", "Group", "Notes"], settings_rows())]
    write_page(
        "canvas-and-blocks/command-palette.md",
        f"This page lists every command in the command palette, which opens with {open_key} "
        f"(Cmd in place of Ctrl on macOS) and groups its commands under the headings below; the Settings "
        f"command opens a second step that lists every settings pane by its group.",
        parts,
    )
    return len(commands), len(settings_rows())


# ---------- property reference ----------

CONTROLS = {
    "OptionToggle": "toggle",
    "ColorInput": "color",
    "FontInput": "font picker",
    "Autocomplete": "autocomplete",
    "RangeInput": "slider",
    "ImageUploadInput": "image upload",
    "InlineInput": "text",
    "CodeEditor": "code editor",
    "Switch": "switch",
    "Button": "button",
    "VisibilityInput": "text",
    "DimensionInput": "autocomplete with units",
    "BackgroundHandler": "background editor",
    "ShadowHandler": "shadow editor",
    "BlockGridLayoutHandler": "grid layout controls",
    "BlockFlexLayoutHandler": "flex layout controls",
    "BlockPositionHandler": "position controls",
    "ObjectEditor": "key and value editor",
    "MoreStylesPanel": "CSS property list",
}
WRAPPERS = {"StylePropertyControl", "BasePropertyControl", "AttributePropertyControl", "InlineInput"}
CSS_WRAPPERS = {"StylePropertyControl", "SplitPropertyControl", "DimensionInput"}

KINDS = {
    "isText": "text", "isContainer": "container", "isImage": "image", "isInput": "input", "isButton": "button",
    "isLink": "link", "isVideo": "video", "isHTML": "HTML", "isSVG": "SVG", "isRoot": "root",
    "isRepeater": "collection", "isGrid": "grid container", "isFlex": "flex container",
}
CONDITION_ATOMS = [
    (r"!blockController\.multipleBlocksSelected\(\)", "single selection"),
    (r"blockController\.multipleBlocksSelected\(\)", "multiple selection"),
    (r"blockController\.getSelectedBlocks\(\)\.length === 1", "single selection"),
    (r"!blockController\.getSelectedBlocks\(\)\[0\]\.parentBlock\?\.isLink\(\)", "not inside a link"),
    (r"!\(blockController\.isHTML\(\) && !blockController\.isSVG\(\)\)", "not a non-SVG HTML block"),
    (r"Boolean\(blockController\.getParentBlock\(\)\?\.isGrid\(\)\)", "child of a grid container"),
    (r"Boolean\(blockController\.getParentBlock\(\)\?\.isFlex\(\)\)", "child of a flex container"),
    (r'blockController\.getAttribute\("type"\) === "radio"', "radio input"),
    (r'blockController\.getAttribute\("href"\)', "has a link"),
    (r'blockController\.getStyle\("transitionDuration"\)', "has a transition speed"),
    (r'blockController\.getStyle\("position"\) !== "static"', "positioned"),
    (r"\(blockController\.getInnerHTML\(\) && !blockController\.isText\(\)\)", "non-text block with inner HTML"),
    (r"hasBorder\(\)", "has a border"),
    (r"Boolean\(getSelectedSVG\(\)\)", "oversized inline SVG"),
    (r"shouldShowOptimizeButton\(backgroundImageURL\(\)\)", "background image is external or convertible to WebP"),
    (r"shouldShowOptimizeButton\(imageUrl\)", "image is external or convertible to WebP"),
    (r'useCanvasStore\(\)\.editingMode != "fragment"', "not while editing a component"),
    (r'canvasStore\.editingMode === "fragment"', "while editing a component"),
    (r"window\.is_developer_mode", "developer mode"),
    (r"Object\.keys\(getStandardProps\(blockController\.getBlockProps\(\)\)\)\.length > 0", "block has props"),
    (r"!blockController\.(is\w+)\(\)", lambda m: "not " + KINDS.get(m.group(1), m.group(1))),
    (r"blockController\.(is\w+)\(\)", lambda m: KINDS.get(m.group(1), m.group(1))),
]

SETTERS = [
    (r'setAttribute\("([\w-]+)"', "{} attribute"),
    (r'toggleAttribute\("([\w-]+)"', "{} attribute"),
    (r'setDataKey\("(\w+)"', "dataKey.{}"),
    (r'setKeyValue\("(\w+)"', "{}"),
    (r'setSpacing\("(\w+)"', "css"),
    (r'setStyle\("(\w+)"', "css"),
    (r"setEditorConfig\(\{\s*(\w+)", "editorConfig.{}"),
    (r"(setClasses)\(", "classes"),
    (r"(setInnerHTML)\(", "innerHTML"),
    (r"(setCustomAttributes)\(", "customAttributes"),
    (r"(toggleClickTracking)\(", "data-track attribute"),
    (r"(setFontFamily)\(", "font-family"),
    (r"(setBlockProp)\(", "prop value"),
]


def kebab(name):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", name).lower()


def describe_condition(raw, where):
    """Turn a blockController predicate into words; empty (and a warning) when a part is unknown."""
    if not raw:
        return ""
    text = raw.split("return")[-1] if "return" in raw else raw
    text = re.sub(r"^\(\)\s*=>\s*", "", re.sub(r"\s+", " ", text.strip()))
    text = text.strip("; }").strip()
    for pattern, replacement in CONDITION_ATOMS:
        text = re.sub(pattern, replacement, text)
    text = text.replace("||", "or").replace("&&", "and")
    if text.startswith("(") and text.endswith(")") and text.count("(") == 1:
        text = text[1:-1].strip()
    if re.search(r"[!.\[\]]|\w\(|blockController", text):
        warn(f"{where}: condition not translated: {text}")
        return ""
    return text


def list_of(raw, file_text):
    """Strings of an inline array, or of the module-level const the array is referenced by."""
    if re.fullmatch(r"\w+", raw):
        raw = block_after(file_text, f"const {raw} =", "[", "]")
    return translated(raw)


def control_name(component, props, file_text):
    inner = props.get("component", "")
    if inner in CONTROLS:
        return CONTROLS[inner]
    if component == "SplitPropertyControl":
        return "four-value input (" + ", ".join(list_of(props.get("splits", ""), file_text)) + ")"
    if component in WRAPPERS:
        if props.get("type", "") == '"select"':
            return "select"
        if props.get("type", "") == '"number"' or any(k in props for k in ("enableSlider", "unitOptions", "min", "max")):
            return "number"
        return "text"
    return CONTROLS.get(component, component)


def options_of(props, component, file_text):
    if component == "DimensionInput":
        # the array sits inside a quoted template attribute, so the string-aware scanner cannot see it
        return ", ".join(translated(re.search(r':options="(\[.*?\])"', read(SRC / "components/DimensionInput.vue"), re.S).group(1)))
    return ", ".join(list_of(props.get("options", ""), file_text))


def writes(obj, top, props, component):
    key = props.get("propertyKey", props.get("property", "")).strip('"')
    targets = []
    if component == "AttributePropertyControl" and key:
        targets.append(f"{key} attribute")
    if "usedStyleProperties" in top:
        targets += translated(top["usedStyleProperties"])
    elif component in CSS_WRAPPERS and key:
        targets.append(kebab(key))
    if not targets:
        for pattern, form in SETTERS:
            for match in re.finditer(pattern, obj):
                targets.append(kebab(match.group(1)) if form == "css" else form.format(match.group(1)))
    return ", ".join(dict.fromkeys(targets))


def optimize_button_label():
    body = block_after(read(SRC / "utils/imageUtils.ts"), "getOptimizeButtonText =")
    return " / ".join(translated(body))


def property_row(obj, file_text, where):
    top = fields(obj)
    component = top.get("component", "")
    if component.startswith('"'):
        return None
    props = fields(returned_object(top.get("getProps", "")))
    label = text_of(props.get("label", ""))
    if not label and "innerText" in top:
        label = optimize_button_label() if "getOptimizeButtonText" in top["innerText"] else text_of(top["innerText"])
        label = re.sub(r"\{\d+\}", "n", label)
    if not label:
        warn(f"{where}: property without a label ({component})")
    return [
        label,
        control_name(component, props, file_text),
        describe_condition(top.get("condition", ""), f"{where} {label or component}"),
        options_of(props, component, file_text),
        writes(obj, top, props, component),
    ]


def gap_row(file_text):
    if "const gapProps" not in file_text:
        return []
    props = fields(block_after(file_text, "const gapProps ="))
    label = text_of(props["label"])
    return [[label, "two-value input (" + ", ".join(list_of(props["splits"], file_text)) + ")",
             "grid container, flex container, or a child of either", "", kebab(props["propertyKey"].strip('"'))]]


def standard_props_rows(file_text):
    """Component Options renders one control per prop, chosen by prop type in getPropsMap."""
    editors = {"ArrayInput": "list editor", "ObjectInput": "object editor"}
    rows = []
    switch = block_after(file_text, "switch (type)")
    for kind, body in re.findall(r'case "(\w+)":\s*map = (\{.*?\});\s*break;', switch, re.S):
        mapped = fields(body)
        control = CONTROLS.get(mapped.get("component", ""), "select" if mapped.get("type") == '"select"' else "")
        rows.append([kind, control, "block has props", "", "prop value"])
    for kind, component in re.findall(r"(\w+): (\w+),", block_after(file_text, "const componentMap")):
        rows.append([kind, editors.get(component, component), "block has props", "", "prop value"])
    rows.append(["string (default)", "text", "block has props", "", "prop value"])
    return rows


def section_files():
    index = read(SRC / "components/BlockPropertySections/index.ts")
    imports = dict(re.findall(r'import (\w+) from "@/components/BlockPropertySections/(\w+)"', index))
    order = re.findall(r"^\s+(\w+),", block_after(index, "const sections", "[", "]"), re.M)
    return [SRC / "components/BlockPropertySections" / f"{imports[name]}.ts" for name in order]


def section_parts(path):
    text = read(path)
    export = fields(block_after(text, "export default"))
    name = text_of(export["name"])
    parts = [heading(name)]
    facts = []
    condition = describe_condition(export.get("condition", ""), f"{path.name} section")
    if condition:
        facts.append(f"Appears for: {condition}.")
    if is_true(export.get("collapsed", "")):
        facts.append("Collapsed by default.")
    if facts:
        parts.append(" ".join(facts))
    properties = export["properties"]
    if properties.startswith("get"):
        rows = standard_props_rows(text)
        parts.append(table(["Prop type", "Control", "Shown for", "Options", "Writes"], rows))
        return parts, len(rows)
    array = block_after(text, f"const {properties} =", "[", "]")
    rows = [property_row(array[s:e], text, path.name) for s, e in spans(array)]
    rows = [row for row in rows if row] + gap_row(text)
    parts.append(table(["Property", "Control", "Shown for", "Options", "Writes"], rows))
    return parts, len(rows)


def build_property_reference():
    parts, count = [], 0
    for path in section_files():
        section, rows = section_parts(path)
        parts += section
        count += rows
    write_page(
        "styling/property-reference.md",
        "This page lists every section of the properties panel in the panel's own order, and for each section "
        "every property with its control, the blocks it appears for, its options, and the CSS property or block "
        "field it writes.",
        parts,
    )
    return count


# ---------- data script API ----------

GLOBAL_NOTES = {
    "safe_get_all": "Permission checks are skipped and there is no page length limit unless you pass one; field names containing ( are dropped",
    "safe_get_list": "Field names containing ( are dropped",
    "get_doc_as_dict": "Returns the document as a dict, not a Document object",
    "get_cached_doc_as_dict": "Returns the cached document as a dict",
    "make_safe_get_request": "Refuses hosts that resolve to a private address",
    "form_dict": "Route variables and query parameters of the request",
    "datautils": "Date, number and string helpers from SAFE_DATA_UTILS",
    "user": "The visitor's user id, Guest when not logged in",
    "read_sql": "SELECT statements only",
    "full_name": "The visitor's full name, Guest when not logged in",
    "lang": "Language of the request, en by default",
    "safe_globals": "Same as the Frappe global of that name",
}


def namespace_from(body, prefix=""):
    """(dotted name, value source) for every entry of a NamespaceDict(...) literal, nested ones flattened."""
    rows = []
    for part in split_top_level(body.strip()[1:-1], "py"):
        key, found, value = part.partition("=")
        key = key.strip()
        if not found or not re.fullmatch(r"\w+", key):
            continue
        value = value.strip()
        if value.startswith("NamespaceDict("):
            rows += namespace_from(value[len("NamespaceDict"):], f"{prefix}{key}.")
        else:
            rows.append((f"{prefix}{key}", value))
    return rows


def backed_by(value):
    value = re.sub(r"\s+", " ", value)
    if value.startswith("frappe._dict("):
        keys = [name for name, _ in namespace_from(value[len("frappe._dict"):])]
        return "dict with " + ", ".join(keys) if keys else "empty dict"
    if re.fullmatch(r"safe_globals(\[\"\w+\"\])+", value):
        return "safe_globals"
    return value if re.fullmatch(r"[\w.]+", value) else ""


def global_rows(entries):
    rows = []
    for name, value in entries:
        target = backed_by(value)
        note = GLOBAL_NOTES.get(target.split(".")[-1], "") if target else GLOBAL_NOTES.get(name.split(".")[-1], "")
        rows.append((f"`{name}`", f"`{target}`" if target else "", note))
    return rows


def frappe_entries(safe_exec):
    """exec_safe_globals layers exec_safe over render_safe_globals, later names winning."""
    merged = dict(namespace_from(block_after(safe_exec, "out = NamespaceDict", "(", ")", "py")))
    merged.update(namespace_from(block_after(safe_exec, "exec_safe = NamespaceDict", "(", ")", "py")))
    return list(merged.items())


def builtins_row(safe_exec):
    body = block_after(safe_exec, "def get_python_builtins", comments="py")
    return ", ".join(f"`{name}`" for name in re.findall(r'"(\w+)":', body))


def build_data_script_api():
    page = read(APP / "builder/doctype/builder_page/builder_page.py")
    component = read(APP / "builder/doctype/builder_component/builder_component.py")
    utils = read(APP / "utils.py")
    safe_exec = read(FRAPPE / "utils/safe_exec.py")
    page_locals = ", ".join(f"`{k}`" for k in fields(block_after(page, "_locals = dict", "(", ")", "py"), "py"))
    component_locals = ", ".join(f"`{k}`" for k in fields(block_after(component, "_locals = dict", "(", ")", "py"), "py"))
    redirect = re.search(r"def redirect\((.*?)\):", page).group(1)
    config_key = re.search(r'SAFE_EXEC_CONFIG_KEY = "(\w+)"', safe_exec).group(1)

    scripts = guarded(page + component, [
        ("execute_script(self.page_data_script, _locals, self.name)", (
            "Page data script", "Every render of the page, and the Data Preview in the editor",
            page_locals, "`data` becomes the page data")),
        ("execute_script(script, _locals, component_name)", (
            "Component data script", "Every render of each instance, and the Component Data Preview in the editor",
            component_locals, "`component` becomes the component data, also passed to the block client script as `component_data`")),
    ])
    names = guarded(page + component, [
        ("_locals = dict(data=frappe._dict(), redirect=redirect)", ("`data`", "Page data script", "An empty `frappe._dict` to fill; every key becomes a data key")),
        ("def redirect(", (f"`redirect({redirect})`", "Page data script", "Stops rendering and sends the visitor to `location`; ignored in the Data Preview")),
        ("component=frappe._dict()", ("`component`", "Component data script", "An empty `frappe._dict` to fill with the component's data")),
        ("props=frappe._dict(props or {})", ("`props`", "Component data script", "The instance's prop values, falling back to each prop's default")),
    ])
    handling = guarded(page + utils + safe_exec, [
        ("frappe.form_dict.update({k: v for k, v in route_variables.items()})", ("Route variables", "Read them from `frappe.form_dict` (also `args`); the editor's Data Preview passes the ones it knows through `get_page_data`")),
        ('del frappe.local.form_dict["_"]', ("Query parameters", "Also in `frappe.form_dict`; the `_` cache-buster key is removed first")),
        ('page_data.pop("__content", None)', ("Reserved key", "`data.__content` is discarded")),
        ('if page_data.get("title"):', ("Page title", "When `data.title` is truthy the browser title is set from `data.page_title`")),
        ("context.update(page_data)", ("Template context", "Every data key is also available to the page's Jinja context, so blocks and head HTML can reference it")),
        ("context.page_data = clean_data(context.page_data)", ("Browser copy", "Functions and methods are stripped, then the rest is written to `window.page_data`")),
        ("if self.dynamic_route or page_data or self.page_data_script:", ("Caching", "A page with a data script is never served from the page cache")),
    ])
    sandbox = guarded(utils, [
        ("if is_safe_exec_enabled():", (f"`{config_key}` is set in common site config", "Frappe's server script globals (`get_safe_globals`)", "`safe_exec`")),
        ("safer_exec(script, None, _locals, script_filename=script_filename)", (f"`{config_key}` is not set", "Builder's smaller namespace (`get_safer_globals`)", "`safer_exec`")),
    ])
    builder_globals = global_rows(namespace_from(block_after(utils, "out = NamespaceDict", "(", ")", "py")))
    builder_extras = guarded(utils, [
        ("out.update(restricted_safe_globals)", ("RestrictedPython `safe_globals`", "", "The restricted builtins RestrictedPython ships")),
        ("out.update(get_python_builtins())", ("Python builtins", "", "See the builtins table")),
    ])
    frappe_globals = global_rows(frappe_entries(safe_exec))
    frappe_extras = guarded(safe_exec, [
        ("out.frappe.update(SAFE_EXCEPTIONS)", ("`frappe.<Exception>`", "`frappe.exceptions`", "Every exception class, so `raise frappe.Redirect` and friends work")),
        ("out.update(safe_globals)", ("RestrictedPython `safe_globals`", "", "The restricted builtins RestrictedPython ships")),
        ("out._print_ = FrappePrintCollector", ("`print`", "", "Allowed; output is collected, not shown to visitors")),
    ])
    parts = [
        heading("Where a data script runs"),
        table(["Script", "Runs", "Names in scope", "Result"], scripts),
        heading("Names in scope"),
        table(["Name", "Script", "What it is"], names),
        heading("What happens to page data"),
        table(["Topic", "Behavior"], handling),
        heading("Sandbox"),
        table(["When", "Globals", "Executor"], sandbox),
        heading("Builder globals"),
        "Available in both sandboxes.",
        table(["Name", "Backed by", "Notes"], builder_globals + builder_extras),
        heading("Frappe globals"),
        f"Available only when `{config_key}` is on; the Builder globals above are then replaced by these.",
        table(["Name", "Backed by", "Notes"], frappe_globals + frappe_extras),
        heading("Python builtins"),
        table(["Builtins"], [(builtins_row(safe_exec),)]),
        "Source: `BuilderPage._get_page_data`, `BuilderPage.get_context` and `redirect` in "
        "builder/builder/doctype/builder_page/builder_page.py; `get_component_data` in "
        "builder/builder/doctype/builder_component/builder_component.py; `execute_script`, `safer_exec`, "
        "`get_safer_globals` and `clean_data` in builder/utils.py; `render_safe_globals`, `exec_safe_globals`, "
        "`get_python_builtins` and `is_safe_exec_enabled` in frappe/utils/safe_exec.py.",
    ]
    write_page(
        "dynamic-content/data-script-api.md",
        "This page lists what a data script can read and call: the names Builder puts in scope, what happens to "
        "the data it returns, and the globals each sandbox exposes.",
        parts,
    )
    return len(scripts) + len(names) + len(handling) + len(sandbox) + len(builder_globals) + len(builder_extras) + len(frappe_globals) + len(frappe_extras) + 1


# ---------- client script API ----------

def sandbox_lists(sandbox):
    blocked_get = ", ".join(f"`{n}`" for n in translated(block_after(sandbox, "BLOCKED_GET", "[", "]")))
    blocked_set = ", ".join(f"`{n}`" for n in translated(block_after(sandbox, "BLOCKED_SET", "[", "]")))
    context = fields(block_after(sandbox, "const context ="))
    undefined = ", ".join(f"`{k}`" for k, v in context.items() if v == "undefined")
    return blocked_get, blocked_set, undefined


def setting_labels():
    doc = json.load(open(APP / "builder/doctype/builder_settings/builder_settings.json"))
    by_name = {f["fieldname"]: f for f in doc["fields"]}
    execute = by_name["execute_block_scripts_in_editor"]
    restrict = by_name["restrict_click_handlers"]
    ui = read(SRC / "components/Settings/GlobalDeveloper.vue")
    execute_label = re.search(r"\{\{ __\(\"(.*?)\"\) \}\}", ui).group(1)
    restrict_label = re.search(r":label=\"__\('(.*?)'\)\"", ui).group(1)
    return execute, restrict, (execute_label, restrict_label)


def build_client_script_api():
    page = read(APP / "builder/doctype/builder_page/builder_page.py")
    scripts_html = read(APP / "templates/generators/webpage_scripts.html")
    page_html = read(APP / "templates/generators/webpage.html")
    client_script = read(APP / "builder/doctype/builder_client_script/builder_client_script.py")
    settings_py = read(APP / "builder/doctype/builder_settings/builder_settings.py")
    sandbox = read(SRC / "utils/scriptSandbox.ts")
    canvas = read(SRC / "components/BuilderCanvas.vue")
    block_vue = read(SRC / "components/BuilderBlock.vue")
    base_page = read(FRAPPE / "website/page_renderers/base_template_page.py")
    execute, restrict, ui_labels = setting_labels()
    blocked_get, blocked_set, undefined = sandbox_lists(sandbox)
    events_api = re.search(r"window\.events=\{(.*?)\}\s*$", page_html, re.M | re.S).group(1)

    kinds = guarded(page + client_script + settings_py + scripts_html, [
        ('if script_doc.script_type == "JavaScript":', (
            "Page script", "Code tab, attached to one page",
            "Minified into a file under /files/page_scripts and loaded with a `script` tag at the end of the body",
            "As the end of the body parses, before `window.page_data` is set; both exist by the time "
            "DOMContentLoaded fires")),
        ("context.setdefault(\"styles\", []).append(script_doc.public_url)", ("Page style", "Code tab, attached to one page", "Minified into a file under /files/page_styles and linked from the head", "With the page's stylesheet")),
        ('self.handle_script_update("script", "JavaScript", "js", "page_scripts")', ("Global script", "Settings, Global, Code", "Same as a page script, loaded on every page before the page scripts", "Same as a page script")),
        ('self.handle_script_update("style", "css", "css", "page_styles")', ("Global style", "Settings, Global, Code", "Same as a page style, on every page", "With the page's stylesheet")),
        ("async function client_script_{script_id}(component_data, props)", (
            "Block client script (JavaScript)", "Properties panel, or the Code tab while editing a component",
            "Wrapped once as `async function client_script_<hash>(component_data, props)` in a script tag at the "
            "top of the root, then called inline for each block",
            "As the block's markup parses, before the page scripts and before `window.page_data` exists")),
        ("@scope {", ("Block client script (CSS)", "Same editor, CSS tab", "Wrapped in `@scope { }` inside a style tag placed inside the block, so selectors only match the block", "With the block's markup")),
    ])
    order = guarded(page + scripts_html + base_page, [
        ('tag.insert(0, shared_state["global_script_tag"])', ("1", "One script tag holding every block script function", "`get_block_html`")),
        ("attach_client_script(tag, block, state)", ("2", "Each block's inline call, `client_script_<hash>.call(element, component_data, props)`, placed after the block's children", "`attach_client_script`, `create_client_script_tag`")),
        ('{% include \'templates/generators/webpage_scripts.html\' %}', ("3", "Global script and page scripts as `script src` tags", "`build_tag`, webpage_scripts.html")),
        ("<script>window.page_data =", ("4", "`window.page_data`", "webpage_scripts.html")),
        ("<script>if (!window.frappe) window.frappe = {};</script>", ("5", "`window.frappe`, an empty object, plus `frappe.csrf_token` when the request has a session", "webpage_scripts.html, `BaseTemplatePage`")),
        ("{{ _body_html | safe }}", ("6", "Body HTML from site settings and page settings", "webpage_scripts.html")),
    ])
    names = guarded(page + sandbox + page_html + scripts_html, [
        ("(client_script_{script_id}).call(", ("`this`", "The block's element", "The block's element on the canvas; in Restricted mode a proxy of it")),
        ("component.component_data if component is defined else", ("`component_data`", "The component data script's result for this instance, `{}` outside a component", "The same, resolved by the editor")),
        ("props if props is defined else", ("`props`", "The instance's prop values, `{}` outside a component", "The same")),
        ("thisRef: thisElement,", ("`document`", "The page document", "The page document in Unrestricted mode; in Restricted mode a proxy of the canvas root, so queries cannot reach the editor")),
        ("window.events=", ("`events`", "`window.events`, see Events", "A copy bound to the canvas root in Restricted mode")),
        ("<script>window.page_data =", ("`window.page_data`", "The page data, once the body has parsed", "Not set")),
        ("if (typeof cleanup !== \"function\") return () => {};", ("Return value", "Ignored", "A returned function runs as cleanup before the script runs again")),
    ])
    events_rows = guarded(events_api, [
        ("dispatch(name,data,target=document)", ("`events.dispatch(name, data, target = document)`", "Fires a `CustomEvent` named `name` on `target` with `data` as `event.detail`")),
        ("listen(name,callback,target=document)", ("`events.listen(name, callback, target = document)`", "Calls `callback(data, event)` for each event; returns a function that removes the listener")),
    ])
    modes = guarded(canvas + block_vue, [
        ('mode !== "Don\'t Execute"', ("Don't Execute", "Block JavaScript never runs on the canvas; the block's HTML attributes are not applied either")),
        ("executeClientScriptRestricted(script.element, canvasContainer.value", ("Restricted (default)", "Runs inside a proxy sandbox scoped to the canvas, see the rules below")),
        ("executeClientScriptUnrestricted(script.element, script.javascript, context)", ("Unrestricted", "Runs against the real editor document with the block's element as `this`")),
    ])
    rerun = guarded(block_vue + canvas, [
        ("{ immediate: true },", ("Runs", "When the block mounts, and again whenever its element, script, component data, resolved props or the setting change; the previous run's cleanup function runs first")),
        ("settingPage ||", ("Skipped", "While the page is still loading, and for a component instance until its component data has arrived")),
        ("blockStyles.set(registrationKey", ("CSS", "Block CSS is applied per breakpoint on the canvas in every mode")),
    ])
    rules = guarded(sandbox, [
        ("BLOCKED_GET", ("Reads that return `undefined`", blocked_get)),
        ("BLOCKED_SET", ("Writes that throw", blocked_set)),
        ("window: undefined,", ("Globals that are `undefined`", undefined)),
        ("Blocked: external node insertion", ("Node insertion", "Inserting a node that lives outside the canvas throws")),
        ("if (builderSettings.doc?.restrict_click_handlers && (type === \"click\" || type === \"dblclick\"))", (
            "Click handlers",
            f"With **{ui_labels[1]}** on (the `{restrict['fieldname']}` setting, default "
            f"{'on' if restrict.get('default') == '1' else 'off'}), adding or removing a `click` or `dblclick` "
            "listener throws")),
        ("eventListeners.forEach(({ target, type, listener, options }) => {", ("Cleanup", "Every listener added through the proxy is removed when the script re-runs or the block unmounts")),
    ])
    options = execute["options"].split("\n")
    parts = [
        heading("Kinds of client script"),
        table(["Kind", "Where you write it", "How it ships", "When it runs"], kinds),
        heading("Load order on a published page"),
        table(["Order", "What", "Source"], order),
        heading("Names in a block client script"),
        table(["Name", "On the published page", "In the editor"], names),
        heading("Events"),
        table(["Function", "Behavior"], events_rows),
        heading("Block scripts in the editor"),
        f"The **{ui_labels[0]}** setting under Settings, Global, Developer (`{execute['fieldname']}`, options "
        + ", ".join(options) + f", default {execute['default']}) decides how the canvas runs block JavaScript.",
        table(["Setting value", "Effect"], modes),
        heading("When the canvas runs a block script"),
        table(["Timing", "Behavior"], rerun),
        heading("Restricted mode rules"),
        table(["Rule", "Detail"], rules),
        "Source: `get_block_html`, `build_tag`, `attach_client_script` and `create_client_script_tag` in "
        "builder/builder/doctype/builder_page/builder_page.py; builder/templates/generators/webpage.html and "
        "webpage_scripts.html; `BuilderClientScript.update_script_file` in "
        "builder/builder/doctype/builder_client_script/builder_client_script.py; `executeClientScriptRestricted` "
        "and `executeClientScriptUnrestricted` in frontend/src/utils/scriptSandbox.ts; `emulateBlockClientScript` "
        "in frontend/src/components/BuilderCanvas.vue; the block script watcher in "
        "frontend/src/components/BuilderBlock.vue; frontend/src/components/Settings/GlobalDeveloper.vue.",
    ]
    write_page(
        "code/client-script-api.md",
        "This page lists what page client scripts and block client scripts can use, how and when Builder runs "
        "them on the published page and on the canvas, and what the developer settings restrict.",
        parts,
    )
    return len(kinds) + len(order) + len(names) + len(events_rows) + len(modes) + len(rerun) + len(rules)


def main():
    global check_mode
    check_mode = "--check" in sys.argv[1:]
    counts = {
        "keyboard shortcuts": build_keyboard_shortcuts(),
        "palette commands, settings panes": build_command_palette(),
        "properties": build_property_reference(),
        "data script rows": build_data_script_api(),
        "client script rows": build_client_script_api(),
    }
    for message in warnings:
        print(f"warning: {message}", file=sys.stderr)
    if check_mode:
        for relative in drifted:
            print(f"would change: docs/{relative}")
        sys.exit(1 if drifted else 0)
    for name, count in counts.items():
        print(f"{name}: {count}")


if __name__ == "__main__":
    main()
