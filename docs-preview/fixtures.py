"""Reset the docs fixture site to a known state: the Fronds template group as a
small published site, one draft page in a folder, one folder per extra template
group so every section can shoot a different site, and the persona survey done.

    /home/frappe/frappe-bench/env/bin/python docs-preview/fixtures.py
"""

import json
import os

import requests

SITE = os.environ.get("DOCS_SITE", "http://docs.localhost:8000")
USER = os.environ.get("DOCS_USER", "Administrator")
PASSWORD = os.environ.get("DOCS_PASSWORD", "admin")

GROUPS = ["quill", "bureau", "lull", "denim", "keys", "mono", "vitae", "nook", "fetch", "aurora", "ridge", "field", "margin"]

PAGES = {
	"fronds_landing": {"page_title": "Home", "route": "home"},
	"fronds_about": {"page_title": "About", "route": "about"},
	"fronds_contact": {"page_title": "Contact", "route": "contact"},
}


class Site:
	def __init__(self):
		self.http = requests.Session()
		self.call("login", usr=USER, pwd=PASSWORD)

	def call(self, endpoint, **kwargs):
		r = self.http.post(f"{SITE}/api/method/{endpoint}", json=kwargs)
		r.raise_for_status()
		return r.json().get("message")

	def names(self, doctype, **filters):
		return [d["name"] for d in self.call("frappe.client.get_list", doctype=doctype, filters=filters, limit_page_length=500)]

	def delete(self, doctype, name):
		self.call("frappe.client.delete", doctype=doctype, name=name)

	def set_value(self, doctype, name, **values):
		return self.call("frappe.client.set_value", doctype=doctype, name=name, fieldname=values)

	def insert(self, doc):
		return self.call("frappe.client.insert", doc=doc)

	def run(self, doctype, name, method, **args):
		return self.call("run_doc_method", dt=doctype, dn=name, method=method, args=json.dumps(args))


def reset(site):
	for name in site.names("Builder Page"):
		site.delete("Builder Page", name)
	for name in site.names("Builder Project Folder"):
		site.delete("Builder Project Folder", name)
	site.set_value("Builder Settings", "Builder Settings", persona_survey_done=1)


def import_fronds(site):
	created = site.call("builder.api.import_template_group", template_group="fronds")
	for name in created:
		title = site.call("frappe.client.get_value", doctype="Builder Page", filters={"name": name}, fieldname="page_title")["page_title"]
		key = f"fronds_{title.lower()}"
		site.set_value("Builder Page", name, **PAGES[key])
		site.run("Builder Page", name, "publish")
	return created


def draft_in_folder(site):
	folder = site.insert({"doctype": "Builder Project Folder", "folder_name": "Campaigns"})["name"]
	name = site.call("builder.api.create_page_from_template", template_page="fronds_landing", project_folder=folder)
	site.set_value("Builder Page", name, page_title="Spring sale", route="spring-sale")
	return name


def import_groups(site):
	created = {}
	for group in GROUPS:
		folder = site.insert({"doctype": "Builder Project Folder", "folder_name": group.title()})["name"]
		created[group] = site.call("builder.api.import_template_group", template_group=group, project_folder=folder)
	return created


if __name__ == "__main__":
	site = Site()
	reset(site)
	pages = import_fronds(site)
	draft = draft_in_folder(site)
	groups = import_groups(site)
	print("published:", pages, "draft:", draft, "groups:", {g: len(p) for g, p in groups.items()})
