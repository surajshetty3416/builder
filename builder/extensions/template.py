# Copyright (c) 2026, Frappe Technologies Pvt Ltd and contributors
# For license information, please see license.txt

"""The open page as Builder renders it, before its data fills in.

An extension that sends a page somewhere Builder does not serve, such as a print
format or an email, needs the same HTML that a visitor gets. It gets Builder's
own renderer through `page.getTemplate`, so it never has to copy it. The answer
is a Jinja template. Its bindings stay as expressions, so the caller renders it
with its own data under the names the page's data script uses.
"""

import bs4 as bs
import frappe

from builder.builder.doctype.builder_page.builder_page import get_block_html, get_google_font_urls
from builder.builder.doctype.builder_token.builder_token import get_variables_css
from builder.builder.doctype.user_font.user_font import get_all_user_fonts
from builder.extensions.installations import NO_BUILDER_ACCESS
from builder.utils import has_page_read


@frappe.whitelist(methods=["POST"])
@has_page_read(NO_BUILDER_ACCESS)
def get_page_template(blocks: str) -> dict:
	"""`blocks` is the canvas tree, so the template matches what the editor shows, saved or not.

	`html` and `css` are both Jinja. A dynamic style lands in `css`, as it does on a page.
	"""
	html, style, font_map, _ = get_block_html(blocks)
	user_fonts = [font for font in get_all_user_fonts() if font.font_name in font_map]
	for font in user_fonts:
		font_map.pop(font.font_name, None)

	return {
		"html": html,
		"css": "".join([get_variables_css(), get_font_faces(user_fonts), get_style_text(style)]),
		"fontUrls": get_google_font_urls(font_map),
	}


def get_style_text(style: str) -> str:
	"""`get_block_html` answers with a whole `<style>` tag. The caller places the rules."""
	return bs.BeautifulSoup(style, "html.parser").style.decode_contents()


def get_font_faces(fonts: list) -> str:
	"""Mirrors the page template, which declares each uploaded font this way."""
	return "".join(
		f'@font-face {{font-family: "{font.font_name}";src: url("{font.font_file}");font-display: swap;}}'
		for font in fonts
	)
