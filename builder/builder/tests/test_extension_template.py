# Copyright (c) 2026, Frappe Technologies Pvt Ltd and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.utils.jinja import render_template

from builder.builder.tests.extension_fixtures import make_user
from builder.extensions.template import get_page_template


def make_blocks():
	title = {
		"blockId": "title",
		"element": "h1",
		"innerHTML": "Title",
		"baseStyles": {"fontFamily": "Lora", "color": "red"},
		"dynamicValues": [{"key": "doc.title", "type": "key", "property": "innerHTML"}],
	}
	return frappe.as_json([{"blockId": "root", "element": "div", "children": [title]}])


class TestExtensionTemplate(FrappeTestCase):
	def tearDown(self):
		frappe.set_user("Administrator")

	def test_leaves_bindings_for_the_caller_to_fill(self):
		template = get_page_template(make_blocks())
		rendered = render_template(template["html"], {"doc": {"title": "Invoice"}})

		self.assertIn("Invoice", rendered)
		self.assertNotIn(">Title<", rendered)

	def test_answers_with_rules_and_font_stylesheets(self):
		template = get_page_template(make_blocks())

		self.assertIn("color: red", template["css"])
		self.assertNotIn("<style", template["css"])
		self.assertTrue(any("family=Lora" in url for url in template["fontUrls"]))

	def test_refuses_a_user_without_builder_access(self):
		frappe.set_user(make_user("template-outsider@example.com", roles=()))

		# the Builder gate throws a plain ValidationError, the way every page-read endpoint does
		with self.assertRaises(frappe.ValidationError):
			get_page_template(make_blocks())
