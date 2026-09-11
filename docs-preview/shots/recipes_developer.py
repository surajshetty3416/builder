"""Developer recipe screenshots. One @shot per frame, named <slug>-<n>.

Every frame needs data, so the shots build scratch state on first use: a custom
doctype "Docs Article" with four records, and six pages in the shared folder
"Docs recipes" (a Margin-styled blog listing and post page, a contact form, a
tabs page, a GitHub repo page and a Jinja HTML block page), all published.
The Margin Head and Margin Colophon instances are copied from the Margin Home
page, which is read only. Run "recipes-developer-cleanup" last: it removes the
pages, scripts, records and doctype it created, and the folder only when no
other writer's pages remain in it.
"""

import copy
import io
import json
import uuid
from pathlib import Path

from PIL import Image

from capture import (
	DIALOG,
	LEFT_PANEL,
	RIGHT_PANEL,
	SITE,
	TOOLBAR,
	VIEWPORT,
	api,
	csrf_headers,
	grab,
	open_editor,
	page_name,
	save,
	select_block,
	settle,
	shot,
)

SECTION = "recipes"
FOLDER = "Docs recipes"
DOCTYPE = "Docs Article"
BLOG = f"{FOLDER} Blog"
POST = f"{FOLDER} Post"
CONTACT = f"{FOLDER} Contact"
TABS = f"{FOLDER} Tabs"
REPO = f"{FOLDER} Repo"
JINJA = f"{FOLDER} Jinja"
CONTACT_JS = "docs-recipes-contact"
TABS_JS = "docs-recipes-tabs"
TABS_CSS = "docs-recipes-tabs-css"
MARGIN_HOME = "Margin · Essays by June Ash"
POPOVER = "div.w-72.flex-col"
FORM_TEMPLATE = Path(__file__).resolve().parents[2] / "builder/builder/builder_block_template/form_1/form_1.json"

PAPER = "var(--ca18c660-50b5-4bd2-8028-1813209680e3, #FBF8F2)"
INK = "var(--ba2386cf-1dc6-4b2e-8caf-102a3e808bbd, #2B2620)"
MOSS = "var(--86098962-8827-4d24-874f-4fbb765fb21d, #3F6B4F)"


def pexels(photo_id):
	return f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg?auto=compress&cs=tinysrgb&w=800"


ARTICLES = [
	{
		"slug": "slow-mornings",
		"title": "The case for slow mornings",
		"published_on": "2026-08-12",
		"cover_image": pexels(1105766),
		"excerpt": "An hour without a screen changes the shape of the whole day. Notes from a month of trying.",
		"body": "<p>The first week was the hardest. I kept reaching for a phone that was in another room, and the reaching itself was the lesson.</p><p>By the third week the mornings had a shape of their own: coffee, a window, a page or two of whatever was on the desk. Nothing happened, which was the point.</p>",
	},
	{
		"slug": "reading-on-paper",
		"title": "Why I still read on paper",
		"published_on": "2026-07-29",
		"cover_image": pexels(2440024),
		"excerpt": "Paper has no notifications, no battery and no opinion about what you should read next.",
		"body": "<p>A book cannot interrupt you. It waits, keeps its place, and never suggests another book while you are still in this one.</p><p>That patience turns out to be most of what I want from reading.</p>",
	},
	{
		"slug": "a-year-without-notifications",
		"title": "A year without notifications",
		"published_on": "2026-07-03",
		"cover_image": pexels(1580271),
		"excerpt": "Twelve months after switching everything off, here is what came back and what did not.",
		"body": "<p>The urgent messages found me anyway. People call when it matters. Everything else, it turns out, could wait until I chose to look.</p><p>What did not come back was the small dread of the badge.</p>",
	},
	{
		"slug": "the-quiet-desk",
		"title": "The quiet desk",
		"published_on": "2026-06-15",
		"cover_image": pexels(3184418),
		"excerpt": "A desk with one thing on it is an argument for doing one thing.",
		"body": "<p>I cleared the desk on a Sunday and left only a notebook. The notebook filled faster than any app ever had.</p><p>Clutter is a list of decisions you have not made yet.</p>",
	},
]

MONTHS_LINE = 'months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]'

LIST_SCRIPT = f"""{MONTHS_LINE}
data.articles = frappe.db.get_all(
    "Docs Article",
    fields=["title", "slug", "excerpt", "cover_image", "published_on"],
    order_by="published_on desc",
    limit_page_length=20,
)
for article in data.articles:
    article.route = "/docs-blog/" + article.slug
    day = article.published_on
    article.date_label = "%d %s %d" % (day.day, months[day.month - 1], day.year)
"""

POST_SCRIPT = f"""{MONTHS_LINE}
rows = frappe.db.get_all(
    "Docs Article",
    filters={{"slug": frappe.form_dict.slug}},
    fields=["title", "slug", "excerpt", "body", "cover_image", "published_on"],
    limit_page_length=1,
)
if rows:
    article = rows[0]
    day = article.published_on
    article.date_label = "%d %s %d" % (day.day, months[day.month - 1], day.year)
    data.article = article
    data.title = article.title
    data.metatags = {{
        "title": article.title,
        "description": article.excerpt,
        "image": article.cover_image,
    }}
else:
    redirect("/docs-blog")
"""

POST_HEAD_HTML = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": {{ article.title | tojson }},
  "description": {{ article.excerpt | tojson }},
  "image": [{{ article.cover_image | tojson }}],
  "datePublished": "{{ article.published_on }}",
  "author": {"@type": "Person", "name": "June Ash"}
}
</script>"""

CONTACT_SCRIPT = """const form = document.querySelector("form");
const message = document.querySelector("[data-role='message']");
const button = form.querySelector("button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const fields = Object.fromEntries(new FormData(form));
  button.disabled = true;
  try {
    const response = await fetch("/api/method/frappe.www.contact.send_message", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Frappe-CSRF-Token": window.frappe?.csrf_token || "",
      },
      body: JSON.stringify({
        sender: fields.email_id,
        subject: "Website enquiry from " + fields.full_name,
        message: fields.message,
      }),
    });
    if (!response.ok) throw new Error(response.statusText);
    form.reset();
    message.textContent = "Thanks, your message is on its way.";
  } catch (error) {
    message.textContent = "Something went wrong. Please try again.";
  }
  message.hidden = false;
  button.disabled = false;
});
"""

TABS_SCRIPT = """const tabs = document.querySelectorAll(".tab");
const panels = document.querySelectorAll(".panel");

function show(name) {
  tabs.forEach((tab) => tab.classList.toggle("is-active", tab.dataset.tab === name));
  panels.forEach((panel) => (panel.hidden = panel.dataset.panel !== name));
}

tabs.forEach((tab) => tab.addEventListener("click", () => show(tab.dataset.tab)));
show(tabs[0].dataset.tab);
"""

TABS_STYLE = """.panel[hidden] {
  display: none;
}
.tab {
  border-bottom: 2px solid transparent;
}
.tab.is-active {
  border-bottom-color: #171717;
}
"""

REPO_SCRIPT = """try:
    repo = frappe.make_get_request("https://api.github.com/repos/frappe/builder")
    data.repo = {
        "name": repo["full_name"],
        "description": repo["description"],
        "stars": repo["stargazers_count"],
        "forks": repo["forks_count"],
        "url": repo["html_url"],
    }
except Exception:
    data.error = "GitHub did not answer. Try again in a minute."
"""

JINJA_SCRIPT = """data.articles = frappe.db.get_all(
    "Docs Article",
    fields=["title", "slug", "published_on"],
    order_by="published_on desc",
    limit_page_length=20,
)
data.show_archive = bool(data.articles)
"""

JINJA_HTML = """<div class="archive">
  <h2>Archive</h2>
  {% if show_archive %}
  <ul>
    {% for article in articles %}
    <li>
      <a href="/docs-blog/{{ article.slug }}">{{ article.title }}</a>
      <small>{{ article.published_on }}</small>
    </li>
    {% endfor %}
  </ul>
  {% else %}
  <p>Nothing here yet.</p>
  {% endif %}
</div>
<style>
  .archive li { margin-bottom: 8px; }
  .archive small { margin-left: 8px; opacity: 0.6; }
</style>"""


def block_id():
	return uuid.uuid4().hex[:10]


def bound(key, property="innerHTML", type="key"):
	return {"key": key, "type": type, "property": property, "comesFrom": "dataScript"}


def text(element, html, name=None, data_key=None, **styles):
	block = {"element": element, "blockId": block_id(), "innerHTML": html, "baseStyles": styles}
	if name:
		block["blockName"] = name
	if data_key:
		block["dataKey"] = data_key
	return block


def container(children, name=None, styles=None, **extra):
	block = {
		"element": "div",
		"blockId": block_id(),
		"baseStyles": {"display": "flex", "flexDirection": "column", **(styles or {})},
		"children": children,
	}
	if name:
		block["blockName"] = name
	block.update(extra)
	return block


def root(children, **styles):
	base = {
		"display": "flex",
		"flexDirection": "column",
		"alignItems": "center",
		"width": "100%",
		"minHeight": "100vh",
		"fontFamily": "Inter",
		**styles,
	}
	return {"element": "div", "originalElement": "body", "blockId": "root", "baseStyles": base, "children": children}


def margin_root(children):
	return root(children, fontFamily="Newsreader", backgroundColor=PAPER, color=INK)


def eyebrow(html, data_key=None, name="Eyebrow"):
	return text(
		"p",
		html,
		name,
		data_key,
		fontFamily="Inter",
		fontSize="10px",
		fontWeight="600",
		letterSpacing="0.16em",
		textTransform="uppercase",
		color=MOSS,
		lineHeight="1.6",
	)


def margin_section(children, name, **styles):
	base = {"gap": "12px", "maxWidth": "1020px", "width": "100%", "padding": "56px 32px 24px", **styles}
	block = container(children, name, base)
	block["mobileStyles"] = {"padding": "32px 18px 16px"}
	return block


def margin_instances(page):
	"""The Head and Colophon instances exactly as the Margin Home page places them."""
	doc = api(page, "get", f"Builder Page/{page_name(page, MARGIN_HOME, folder='Margin')}")
	blocks = json.loads(doc.get("draft_blocks") or doc.get("blocks"))
	kids = (blocks[0] if isinstance(blocks, list) else blocks)["children"]
	head = next(k for k in kids if k.get("extendedFromComponent") == "margin_head")
	foot = next(k for k in kids if k.get("extendedFromComponent") == "margin_colophon")
	return copy.deepcopy(head), copy.deepcopy(foot)


def blog_blocks(head, foot):
	image = {
		"element": "img",
		"blockId": block_id(),
		"blockName": "Cover",
		"attributes": {"src": ARTICLES[0]["cover_image"], "alt": ""},
		"dataKey": bound("cover_image", "src", "attribute"),
		"baseStyles": {"width": "240px", "height": "160px", "objectFit": "cover", "borderRadius": "4px", "flexShrink": 0},
	}
	copy_column = container(
		[
			eyebrow("12 August 2026", bound("date_label"), "Date"),
			text("h2", "Article title", "Title", bound("title"), fontSize="26px", fontWeight="500", lineHeight="1.2"),
			text("p", "Excerpt", "Excerpt", bound("excerpt"), fontSize="17px", lineHeight="1.6"),
			{
				"element": "a",
				"blockId": block_id(),
				"blockName": "Read link",
				"innerHTML": "Read the essay",
				"attributes": {"href": "#"},
				"dataKey": bound("route", "href", "attribute"),
				"baseStyles": {"fontSize": "17px", "fontStyle": "italic", "fontWeight": "500", "color": MOSS, "textDecoration": "none"},
			},
		],
		"Copy",
		{"gap": "8px", "flex": "1"},
	)
	card = container([image, copy_column], "Article card", {"flexDirection": "row", "gap": "24px", "alignItems": "flex-start"})
	collection = margin_section(
		[card],
		"Articles",
		gap="32px",
		padding="24px 32px 64px",
		height="fit-content",
	)
	collection["isRepeaterBlock"] = True
	collection["dataKey"] = {"key": "articles", "comesFrom": "dataScript"}
	intro = margin_section(
		[
			eyebrow("Journal"),
			text("h1", "Notes from the margin", "Heading", fontSize="44px", fontWeight="500", lineHeight="1.1"),
			text("p", "Essays on reading, attention and slow work.", "Intro", fontSize="18px", lineHeight="1.6"),
		],
		"Section · Intro",
	)
	return [margin_root([head, intro, collection, foot])]


def post_blocks(head, foot):
	cover = {
		"element": "img",
		"blockId": block_id(),
		"blockName": "Cover",
		"attributes": {"src": ARTICLES[0]["cover_image"], "alt": ""},
		"dataKey": bound("article.cover_image", "src", "attribute"),
		"baseStyles": {"width": "100%", "height": "380px", "objectFit": "cover", "borderRadius": "4px"},
	}
	body = text("div", "<p>Body</p>", "Body", bound("article.body"), fontSize="18px", lineHeight="1.7")
	body["classes"] = ["__text_block__"]
	article = margin_section(
		[
			eyebrow("12 August 2026", bound("article.date_label"), "Date"),
			text("h1", "Article title", "Title", bound("article.title"), fontSize="44px", fontWeight="500", lineHeight="1.1"),
			text("p", "Excerpt", "Excerpt", bound("article.excerpt"), fontSize="20px", fontStyle="italic", lineHeight="1.5"),
			cover,
			body,
			{
				"element": "a",
				"blockId": block_id(),
				"blockName": "Back link",
				"innerHTML": "Back to all essays",
				"attributes": {"href": "/docs-blog"},
				"baseStyles": {"fontSize": "17px", "fontStyle": "italic", "fontWeight": "500", "color": MOSS, "textDecoration": "none"},
			},
		],
		"Article",
		gap="16px",
		maxWidth="760px",
		padding="56px 32px 64px",
	)
	return [margin_root([head, article, foot])]


def contact_blocks():
	form = json.loads(json.loads(FORM_TEMPLATE.read_text())["block"])
	form["blockName"] = "Form"
	message = text("p", "Thanks, your message is on its way.", "Message", fontSize="14px", color="#3F6B4F")
	message["customAttributes"] = {"data-role": "message", "hidden": ""}
	return [
		root(
			[
				text("h1", "Get in touch", "Heading", fontSize="40px", fontWeight="700"),
				text("p", "We reply within two working days.", "Intro", fontSize="16px", color="#6b7280"),
				form,
				message,
			],
			paddingTop="64px",
			paddingBottom="64px",
			gap="24px",
		)
	]


def tab(label, name):
	return {
		"element": "button",
		"blockId": block_id(),
		"blockName": f"Tab · {label}",
		"innerHTML": label,
		"classes": ["tab"],
		"customAttributes": {"data-tab": name, "type": "button"},
		"baseStyles": {"padding": "8px 4px", "fontSize": "16px", "background": "transparent", "border": "none"},
	}


def panel(name, heading, copy_text):
	block = container(
		[
			text("h2", heading, "Heading", fontSize="24px", fontWeight="600"),
			text("p", copy_text, "Copy", fontSize="16px", color="#6b7280", lineHeight="1.6"),
		],
		f"Panel · {heading}",
		{"gap": "8px", "width": "520px"},
	)
	block["classes"] = ["panel"]
	block["customAttributes"] = {"data-panel": name}
	return block


def tabs_blocks():
	tabs = container(
		[tab("Monthly", "monthly"), tab("Yearly", "yearly"), tab("Team", "team")],
		"Tabs",
		{"flexDirection": "row", "gap": "24px", "width": "520px", "borderBottom": "1px solid #e5e7eb"},
	)
	return [
		root(
			[
				text("h1", "Plans", "Heading", fontSize="40px", fontWeight="700"),
				tabs,
				panel("monthly", "Monthly", "Pay as you go, cancel any time. 12 dollars a month."),
				panel("yearly", "Yearly", "Two months free when you pay for the year. 120 dollars a year."),
				panel("team", "Team", "Five seats, shared billing and priority support. 40 dollars a month."),
			],
			paddingTop="64px",
			paddingBottom="64px",
			gap="24px",
		)
	]


def repo_blocks():
	stat = lambda label, key: container(
		[
			text("p", "0", label, bound(key), fontSize="32px", fontWeight="700"),
			text("p", label, None, None, fontSize="14px", color="#6b7280"),
		],
		label,
		{"gap": "4px"},
	)
	error = text("p", "GitHub did not answer.", "Error", bound("error"), fontSize="14px", color="#b91c1c")
	error["visibilityCondition"] = "error"
	return [
		root(
			[
				text("h1", "frappe/builder", "Name", bound("repo.name"), fontSize="40px", fontWeight="700"),
				text("p", "Description", "Description", bound("repo.description"), fontSize="18px", color="#6b7280"),
				container([stat("Stars", "repo.stars"), stat("Forks", "repo.forks")], "Stats", {"flexDirection": "row", "gap": "48px"}),
				{
					"element": "a",
					"blockId": block_id(),
					"blockName": "Repo link",
					"innerHTML": "Open on GitHub",
					"attributes": {"href": "#"},
					"dataKey": bound("repo.url", "href", "attribute"),
					"baseStyles": {"fontSize": "16px", "color": "#2563eb", "textDecoration": "underline"},
				},
				error,
			],
			paddingTop="64px",
			paddingBottom="64px",
			gap="24px",
		)
	]


def jinja_blocks():
	html = {
		"element": "div",
		"originalElement": "__raw_html__",
		"blockId": block_id(),
		"blockName": "Archive HTML",
		"innerHTML": JINJA_HTML,
		"baseStyles": {"width": "520px", "height": "fit-content"},
	}
	return [
		root(
			[
				text("h1", "Essays", "Heading", fontSize="40px", fontWeight="700"),
				text("p", "Rendered by Jinja on the server.", "Intro", fontSize="16px", color="#6b7280"),
				html,
			],
			paddingTop="64px",
			paddingBottom="64px",
			gap="24px",
		)
	]


def ensure_folder(page):
	folders = api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})})
	if not folders:
		api(page, "post", "Builder Project Folder", data={"folder_name": FOLDER})


def ensure_doctype(page):
	if api(page, "get", "DocType", params={"filters": json.dumps({"name": DOCTYPE})}):
		return
	api(
		page,
		"post",
		"DocType",
		data={
			"name": DOCTYPE,
			"module": "Custom",
			"custom": 1,
			"autoname": "field:slug",
			"fields": [
				{"fieldname": "title", "label": "Title", "fieldtype": "Data", "reqd": 1},
				{"fieldname": "slug", "label": "Slug", "fieldtype": "Data", "reqd": 1, "unique": 1},
				{"fieldname": "published_on", "label": "Published On", "fieldtype": "Date"},
				{"fieldname": "cover_image", "label": "Cover Image", "fieldtype": "Data"},
				{"fieldname": "excerpt", "label": "Excerpt", "fieldtype": "Small Text"},
				{"fieldname": "body", "label": "Body", "fieldtype": "Text Editor"},
			],
			"permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}],
		},
	)


def ensure_articles(page):
	for article in ARTICLES:
		if not api(page, "get", DOCTYPE, params={"filters": json.dumps({"slug": article["slug"]})}):
			api(page, "post", DOCTYPE, data=article)


def ensure_script(page, name, script_type, script):
	if api(page, "get", "Builder Client Script", params={"filters": json.dumps({"name": name})}):
		return
	api(page, "post", "Builder Client Script", data={"name": name, "script_type": script_type, "script": script})


def publish(page, name):
	response = page.request.post(
		f"{SITE}/api/method/run_doc_method",
		data={"dt": "Builder Page", "dn": name, "method": "publish"},
		headers=csrf_headers(page),
	)
	assert response.ok, f"publish {name}: {response.status} {response.text()[:200]}"


def scratch_page(page, title, route, blocks, **fields):
	existing = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": title})})
	if existing:
		return existing[0]["name"]
	doc = {
		"page_title": title,
		"project_folder": FOLDER,
		"route": route,
		"blocks": json.dumps(blocks),
		"draft_blocks": json.dumps(blocks),
		**fields,
	}
	name = api(page, "post", "Builder Page", data=doc)["name"]
	publish(page, name)
	return name


def setup(page):
	ensure_folder(page)
	ensure_doctype(page)
	ensure_articles(page)
	ensure_script(page, CONTACT_JS, "JavaScript", CONTACT_SCRIPT)
	ensure_script(page, TABS_JS, "JavaScript", TABS_SCRIPT)
	ensure_script(page, TABS_CSS, "CSS", TABS_STYLE)
	head, foot = margin_instances(page)
	scratch_page(page, BLOG, "docs-blog", blog_blocks(head, foot), page_data_script=LIST_SCRIPT)
	scratch_page(
		page,
		POST,
		"docs-blog/:slug",
		post_blocks(head, foot),
		page_data_script=POST_SCRIPT,
		head_html=POST_HEAD_HTML,
		disable_indexing=1,
	)
	scratch_page(page, CONTACT, "docs-recipes-contact", contact_blocks(), client_scripts=[{"builder_script": CONTACT_JS}])
	scratch_page(
		page,
		TABS,
		"docs-recipes-tabs",
		tabs_blocks(),
		client_scripts=[{"builder_script": TABS_JS}, {"builder_script": TABS_CSS}],
	)
	scratch_page(page, REPO, "docs-recipes-repo", repo_blocks(), page_data_script=REPO_SCRIPT)
	scratch_page(page, JINJA, "docs-recipes-jinja", jinja_blocks(), page_data_script=JINJA_SCRIPT)


def open_tab(page, index):
	page.locator(LEFT_PANEL).locator("button").nth(index).click()
	settle(page, 800)


def select_layer(page, label):
	open_tab(page, 1)
	page.locator(LEFT_PANEL).locator(".layer-label", has_text=label).first.click()
	settle(page, 1000)


def open_settings_pane(page, label):
	"""Index 0 is the Current Page entry; Code exists in both groups."""
	page.locator(f"{TOOLBAR} .right-3 button").first.click()
	page.wait_for_selector(DIALOG)
	settle(page, 1000)
	page.locator(DIALOG).get_by_role("button", name=label, exact=True).nth(0).click()
	settle(page, 1200)


def open_code_dialog(page, button):
	open_tab(page, 3)
	page.locator(LEFT_PANEL).get_by_role("button", name=button, exact=True).click()
	page.wait_for_selector(DIALOG)
	settle(page, 2500)


# Blog listing and post pages


@shot(SECTION, "blog-1")
def listing_with_collection(page):
	setup(page)
	open_editor(page, BLOG, folder=FOLDER)
	select_layer(page, "Articles")
	page.locator(RIGHT_PANEL).get_by_text("Collection", exact=True).first.scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page), SECTION, "blog-1")


@shot(SECTION, "blog-2")
def post_route_popover(page):
	setup(page)
	open_editor(page, POST, folder=FOLDER)
	page.locator(f"{TOOLBAR} > div:nth-child(2)").click()
	page.wait_for_selector("text=URL Variables")
	page.locator(POPOVER).locator("input").last.fill(ARTICLES[0]["slug"])
	page.keyboard.press("Tab")
	settle(page, 1500)
	save(grab(page, POPOVER, padding=24), SECTION, "blog-2")


@shot(SECTION, "blog-3")
def published_post(page):
	setup(page)
	page.goto(f"{SITE}/docs-blog/{ARTICLES[0]['slug']}")
	settle(page, 2500)
	save(grab(page), SECTION, "blog-3")


# Dynamic metadata


@shot(SECTION, "dynamic-metadata-1")
def post_view_source(page):
	setup(page)
	page.goto(f"view-source:{SITE}/docs-blog/{ARTICLES[0]['slug']}")
	settle(page, 1500)
	# every meta tag, og and twitter copies included, sits on one source line
	page.get_by_label("Line wrap").check()
	settle(page, 500)
	title = page.locator("tr", has_text="<title>").first
	title.evaluate("el => el.scrollIntoView({block: 'center'})")
	settle(page, 500)
	top = title.bounding_box()["y"]
	end = page.locator("tr", has_text="reset.css").first.bounding_box()
	clip = {"x": 0, "y": top, "width": VIEWPORT["width"], "height": end["y"] + end["height"] - top}
	save(Image.open(io.BytesIO(page.screenshot(clip=clip))), SECTION, "dynamic-metadata-1")


# Structured data


@shot(SECTION, "structured-data-1")
def head_html_with_json_ld(page):
	setup(page)
	open_editor(page, POST, folder=FOLDER)
	open_settings_pane(page, "Code")
	save(grab(page, DIALOG), SECTION, "structured-data-1")
	page.keyboard.press("Escape")


# Contact form


@shot(SECTION, "contact-form-1")
def form_on_canvas(page):
	setup(page)
	open_editor(page, CONTACT, folder=FOLDER)
	page.locator(".canvas input[placeholder='Email']").first.click(force=True)
	settle(page, 800)
	save(grab(page), SECTION, "contact-form-1")


@shot(SECTION, "contact-form-2")
def input_options(page):
	setup(page)
	open_editor(page, CONTACT, folder=FOLDER)
	page.locator(".canvas input[placeholder='Email']").first.click(force=True)
	settle(page, 800)
	page.locator(RIGHT_PANEL).get_by_text("Input Options", exact=True).first.scroll_into_view_if_needed()
	settle(page, 500)
	save(grab(page, RIGHT_PANEL, from_text="Input Options", height=150), SECTION, "contact-form-2")


# Interactivity


@shot(SECTION, "interactivity-1")
def tabs_script_dialog(page):
	setup(page)
	open_editor(page, TABS, folder=FOLDER)
	open_code_dialog(page, "Client Script")
	save(grab(page, DIALOG), SECTION, "interactivity-1")
	page.keyboard.press("Escape")


@shot(SECTION, "interactivity-2")
def published_tabs(page):
	setup(page)
	page.goto(f"{SITE}/docs-recipes-tabs")
	settle(page, 1500)
	page.get_by_role("button", name="Yearly").click()
	settle(page, 500)
	save(grab(page), SECTION, "interactivity-2")


# External API


@shot(SECTION, "external-api-1")
def repo_data_script(page):
	setup(page)
	open_editor(page, REPO, folder=FOLDER)
	open_code_dialog(page, "Data Script")
	save(grab(page, DIALOG), SECTION, "external-api-1")
	page.keyboard.press("Escape")


# Jinja in an HTML block


@shot(SECTION, "jinja-in-html-1")
def jinja_html_dialog(page):
	setup(page)
	open_editor(page, JINJA, folder=FOLDER)
	page.locator(".canvas [data-block-id]", has_text="{% for").last.dblclick(force=True)
	page.wait_for_selector(DIALOG)
	settle(page, 1500)
	save(grab(page, DIALOG), SECTION, "jinja-in-html-1")
	page.keyboard.press("Escape")


@shot(SECTION, "jinja-in-html-2")
def published_jinja(page):
	setup(page)
	page.goto(f"{SITE}/docs-recipes-jinja")
	settle(page, 1500)
	save(grab(page), SECTION, "jinja-in-html-2")


# How a page is rendered (Code section)


@shot("code", "how-a-page-renders-1")
def vitae_code_tab(page):
	open_editor(page, "Adrien Vale · Fractional CFO", folder="Vitae")
	open_tab(page, 3)
	save(grab(page, LEFT_PANEL, height=420), "code", "how-a-page-renders-1")


@shot(SECTION, "recipes-developer-cleanup")
def cleanup(page):
	"""Delete the scratch pages, scripts, records and doctype. Run last."""
	titles = [BLOG, POST, CONTACT, TABS, REPO, JINJA]
	pages = api(page, "get", "Builder Page", params={"filters": json.dumps({"page_title": ["in", titles]})})
	for doc in pages:
		api(page, "delete", f"Builder Page/{doc['name']}")
	for name in (CONTACT_JS, TABS_JS, TABS_CSS):
		if api(page, "get", "Builder Client Script", params={"filters": json.dumps({"name": name})}):
			api(page, "delete", f"Builder Client Script/{name}")
	if api(page, "get", "DocType", params={"filters": json.dumps({"name": DOCTYPE})}):
		for doc in api(page, "get", DOCTYPE, params={"limit_page_length": 100}):
			api(page, "delete", f"{DOCTYPE}/{doc['name']}")
		api(page, "delete", f"DocType/{DOCTYPE}")
	# the folder is shared with another writer, so it goes only when nothing is left in it
	remaining = api(page, "get", "Builder Page", params={"filters": json.dumps({"project_folder": FOLDER})})
	if not remaining:
		for doc in api(page, "get", "Builder Project Folder", params={"filters": json.dumps({"folder_name": FOLDER})}):
			api(page, "delete", f"Builder Project Folder/{doc['name']}")
	print(f"deleted {len(pages)} scratch pages")
