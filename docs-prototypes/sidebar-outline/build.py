"""Throwaway: inject data.json into template.html and emit the markdown outlines."""

import json
from pathlib import Path

here = Path(__file__).parent
data = json.loads((here / "data.json").read_text())
pages = {p["id"]: p for p in data["pages"]}

ids_used = {pid for v in data["variants"].values() for s in v["sections"] for pid in s.get("pages", []) + [p for g in s.get("groups", []) for p in g["pages"]]}
for key, v in data["variants"].items():
    seen = [pid for s in v["sections"] for pid in s.get("pages", []) + [p for g in s.get("groups", []) for p in g["pages"]]]
    missing = set(pages) - set(seen)
    dupes = {x for x in seen if seen.count(x) > 1}
    unknown = set(seen) - set(pages)
    assert not missing, f"variant {key} misses {sorted(missing)}"
    assert not dupes, f"variant {key} repeats {sorted(dupes)}"
    assert not unknown, f"variant {key} names unknown pages {sorted(unknown)}"

html = (here / "template.html").read_text().replace("/*DATA*/", json.dumps(data, ensure_ascii=False))
(here / "sidebar-outline.html").write_text(html)


def line(pid):
    p = pages[pid]
    flags = f" [{', '.join(p['flags'])}]" if p["flags"] else ""
    return f"- **{p['title']}** ({p['kind']}, {p['audience']}){flags}: {p['brief']}"


for key, v in data["variants"].items():
    out = [f"# Variant {key}: {v['name']}", "", v["thesis"], ""]
    for s in v["sections"]:
        out += [f"## {s['title']}"]
        out += [line(pid) for pid in s.get("pages", [])]
        for g in s.get("groups", []):
            out += ["", f"### {g['title']}"] + [line(pid) for pid in g["pages"]]
        out.append("")
    (here / f"outline-{key}.md").write_text("\n".join(out))

inv = ["# Page inventory (shared by all variants)", "", f"{len(pages)} pages. Kinds: " + ", ".join(data["kinds"]) + ".", ""]
inv += [f"- `{p['id']}` {line(p['id'])[2:]}" for p in data["pages"]]
(here / "inventory.md").write_text("\n".join(inv) + "\n")
print(f"ok: {len(pages)} pages, variants {', '.join(data['variants'])}")
