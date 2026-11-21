"""How the properties panel sees a block: its type and the controls it shows.

Mirrors frontend/src/block.ts (isText, isContainer, isHTML, ...) and the
conditions in frontend/src/components/BlockPropertySections/ as of efa96dec.
"""

import re

TEXT_ELEMENTS = {
	"span", "h1", "p", "b", "h2", "h3", "h4", "h5", "h6", "label", "a", "cite",
	"li", "strong", "em", "i", "blockquote", "summary",
}
CONTAINER_ELEMENTS = {"section", "div"}
INPUT_ELEMENTS = {"input", "textarea", "select"}
HTML_TAG = re.compile(r"<[a-z][\s\S]*>", re.I)

BACKGROUND = [
	"background", "backgroundAttachment", "backgroundBlendMode", "backgroundClip", "backgroundColor",
	"backgroundImage", "backgroundOrigin", "backgroundPosition", "backgroundRepeat", "backgroundSize",
]
RADIUS = [
	"borderRadius", "borderTopLeftRadius", "borderTopRightRadius", "borderBottomRightRadius",
	"borderBottomLeftRadius",
]
SIDES = ["Top", "Right", "Bottom", "Left"]

# control label -> style keys it edits (usedStyleProperties / propertyKey in the sections)
CONTROLS = {
	"Position": ["position"],
	"Font family": ["fontFamily"],
	"Font weight": ["fontWeight"],
	"Font size": ["fontSize"],
	"Line height": ["lineHeight"],
	"Letter spacing": ["letterSpacing"],
	"Text transform": ["textTransform"],
	"Text align": ["textAlign"],
	"Opacity": ["opacity"],
	"Background": BACKGROUND,
	"Text color": ["color"],
	"Border color": ["border", "borderColor"],
	"Shadow": ["boxShadow"],
	"Radius": RADIUS,
	"Z-index": ["zIndex"],
	"Overflow X": ["overflowX"],
	"Overflow Y": ["overflowY"],
	"Cursor": ["cursor"],
	"Rotation": ["rotate"],
	"Width": ["width"],
	"Min width": ["minWidth"],
	"Max width": ["maxWidth"],
	"Height": ["height"],
	"Min height": ["minHeight"],
	"Max height": ["maxHeight"],
	"Display (Stack/Grid)": ["display"],
	"Direction": ["flexDirection"],
	"Placement (align-items)": ["alignItems"],
	"Distribution (justify-content)": ["justifyContent"],
	"Gap": ["gap", "rowGap", "columnGap"],
	"Wrap": ["flexWrap"],
	"Grid columns": ["gridTemplateColumns"],
	"Grow (flex child)": ["flexGrow"],
	"Shrink (flex child)": ["flexShrink"],
	"Order (flex child)": ["order"],
	"Margin": ["margin"] + [f"margin{side}" for side in SIDES],
	"Padding": ["padding"] + [f"padding{side}" for side in SIDES],
	"Transition speed": ["transitionDuration"],
}

# every style key some section edits (propertyKey or usedStyleProperties); the rest only
# appear under More Styles (utils/stylePropertiesWithControls.ts)
CONTROLLED_KEYS = {key for keys in CONTROLS.values() for key in keys} | {
	"borderWidth", "borderStyle", "top", "right", "bottom", "left", "transitionTimingFunction",
	"transitionProperty", "objectFit", "objectPosition", "objectViewBox", "alignContent", "alignSelf",
	"flexBasis", "flexFlow", "justifySelf", "gridAutoColumns", "gridAutoFlow", "gridAutoRows", "gridColumn",
	"gridColumnEnd", "gridColumnStart", "gridRow", "gridRowEnd", "gridRowStart", "gridTemplate",
	"gridTemplateAreas", "gridTemplateRows", "justifyItems", "placeContent", "placeItems", "placeSelf", "flex",
}

ALWAYS = [
	"Position", "Opacity", "Background", "Text color", "Border color", "Shadow", "Radius",
	"Overflow X", "Overflow Y", "Cursor", "Rotation", "Width", "Min width", "Max width", "Height",
	"Min height", "Max height", "Margin", "Padding", "Transition speed",
]
FLEX = ["Direction", "Placement (align-items)", "Distribution (justify-content)", "Gap", "Wrap"]
FLEX_CHILD = ["Grow (flex child)", "Shrink (flex child)", "Order (flex child)"]
# shown, but inside a section that starts collapsed
COLLAPSED = {"Transition speed"}


def block_type(block, inside_svg=False):
	"""Reporting type, checked in the order the panel's predicates overlap."""
	element = block.get("element")
	inner = block.get("innerHTML") or ""
	if inside_svg:
		return "svg"
	if element == "video" or inner.startswith("<video"):
		return "video"
	if element == "svg" or inner.startswith("<svg"):
		return "svg"
	if is_html(block):
		return "html"
	if element == "img":
		return "image"
	if element in INPUT_ELEMENTS or block.get("originalElement") == "input":
		return "input"
	if element in ("a", "button"):
		return "link/button"
	if element in TEXT_ELEMENTS:
		return "text"
	if element in CONTAINER_ELEMENTS:
		return "container"
	return "other"


def is_html(block):
	inner = block.get("innerHTML") or ""
	element = block.get("element")
	return block.get("originalElement") == "__raw_html__" or (
		bool(HTML_TAG.search(inner)) and element not in TEXT_ELEMENTS
	)


def shown_controls(block, parent_styles, styles):
	"""Style controls the panel renders for this block on desktop, before any search."""
	element = block.get("element")
	kind = block_type(block)
	is_text = element in TEXT_ELEMENTS
	is_container = element in CONTAINER_ELEMENTS
	is_input = kind == "input"
	shown = list(ALWAYS)
	if styles.get("position") != "static":
		shown.append("Z-index")
	shown += typography_controls(is_text, is_container, is_input)
	if kind not in ("html", "image", "svg", "video", "input"):
		shown += layout_controls(is_text, styles, parent_styles)
	return shown


def typography_controls(is_text, is_container, is_input):
	if not (is_text or is_container or is_input):
		return []
	shown = ["Font weight"]
	if is_text or is_container:
		shown.append("Font family")
	if is_text or is_input:
		shown.append("Font size")
	if is_text:
		shown += ["Line height", "Letter spacing", "Text transform", "Text align"]
	return shown


def layout_controls(is_text, styles, parent_styles):
	shown = [] if is_text else ["Display (Stack/Grid)"]
	if styles.get("display") == "flex":
		shown += FLEX
	if styles.get("display") == "grid":
		shown += ["Grid columns", "Gap"]
	if parent_styles.get("display") == "flex":
		shown += FLEX_CHILD
	return shown
