"""Create the docs/ tree from outline.json: one folder per section, one page per
entry, a hub index.md per section and the .wiki.json sidebar.

Pages are written only when missing. Hubs, the root landing and .wiki.json are
regenerated while their front matter carries `generated: true`.

    python3 docs-preview/scaffold.py
"""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
docs = root / "docs"
outline = json.loads((root / "docs-preview" / "outline.json").read_text())


def front_matter(**fields):
    lines = [f"{k}: {json.dumps(v) if isinstance(v, str) else str(v).lower()}" for k, v in fields.items() if v is not None]
    return "---\n" + "\n".join(lines) + "\n---\n\n"


def is_generated(path):
    return not path.exists() or re.search(r"^generated: true$", path.read_text(), re.M)


def page_stub(page):
    flags = ", ".join(page["flags"]) or "none"
    return (
        f":::note[Draft]\n"
        f"{outline['kinds'][page['kind']]} Written for {outline['audiences'][page['audience']].lower()}. Flags: {flags}.\n\n"
        f"{page['brief']}\n"
        f":::\n"
    )


def deck(page):
    return page["brief"].split(". ")[0].rstrip(".") + "."


def write_page(section, page, position):
    path = docs / section["dir"] / f"{page['slug']}.md"
    if path.exists():
        return
    path.write_text(front_matter(title=page["title"], slug=page["slug"], sidebar_position=position, description=deck(page)) + page_stub(page))


def write_hub(section, position):
    path = docs / section["dir"] / "index.md"
    if not is_generated(path):
        return
    body = "\n".join(f"- [{p['title']}]({p['slug']}.md): {deck(p)}" for p in section["pages"])
    path.write_text(front_matter(title=section["title"], sidebar_position=position, generated=True) + body + "\n")


def write_root():
    path = docs / "index.md"
    if not is_generated(path):
        return
    body = "\n".join(f"- [{s['title']}]({s['dir']}/index.md): {s['pages'][0]['title']} and {len(s['pages']) - 1} more pages." for s in outline["sections"])
    path.write_text(front_matter(title="Frappe Builder documentation", generated=True) + body + "\n")


def write_wiki_json():
    sidebar = ["index.md"] + [{"label": s["title"], "autogenerate": {"directory": s["dir"]}} for s in outline["sections"]]
    (docs / ".wiki.json").write_text(json.dumps({"sidebar": sidebar}, indent=2) + "\n")


for i, section in enumerate(outline["sections"], 1):
    (docs / section["dir"] / "images").mkdir(parents=True, exist_ok=True)
    write_hub(section, i)
    for j, page in enumerate(section["pages"], 1):
        write_page(section, page, j)
write_root()
write_wiki_json()
print(f"{len(outline['sections'])} sections, {sum(len(s['pages']) for s in outline['sections'])} pages")
