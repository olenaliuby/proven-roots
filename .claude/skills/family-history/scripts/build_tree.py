"""Build the tree page: one HTML file with the data and the proof images inside.

    python3 SKILL/scripts/build_tree.py my-family/family.json my-family/tree.html [--hide-living]

--hide-living removes names, dates, places, notes and documents of people who are, or may be, alive.
"""
import argparse
import base64
import html
import io
import json
import re
from pathlib import Path

from PIL import Image

from check_family import check
from family import independent, kinship, load, maybe_living

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("family")
ap.add_argument("output")
ap.add_argument("--hide-living", action="store_true")
a = ap.parse_args()
source = Path(a.family)
data = load(source)
errors, _ = check(data, source.parent)
if errors:
    raise SystemExit("Fix family.json first:\n" + "\n".join(errors))
if a.hide_living:
    hidden = {i for i, p in data["people"].items() if maybe_living(p)}
    for i in hidden:
        data["people"][i] = {"name": "Living person", "living": True}
    # a link to a living person keeps its shape only: the reasons and records may describe them
    for link in data["links"]:
        if hidden & {link.get("child"), *link.get("parents", []), *link.get("couple", [])}:
            for k in set(link) - {"child", "parents", "couple"}:
                del link[k]
            link["level"] = "family"
    used = {d for x in [*data["people"].values(), *data["links"]] for d in x.get("docs", [])}
    data["docs"] = {k: v for k, v in data["docs"].items() if k in used}
    data["questions"] = [q for q in data["questions"] if not hidden & set(q.get("people", []))]
    # the keys can be names too, so replace them everywhere
    key = {i: f"living-{n}" for n, i in enumerate(sorted(hidden), 1)}
    data["people"] = {key.get(i, i): p for i, p in data["people"].items()}
    for link in data["links"]:
        for k in ("parents", "couple"):
            if k in link:
                link[k] = [key.get(j, j) for j in link[k]]
        if "child" in link:
            link["child"] = key.get(link["child"], link["child"])
    data["me"] = key.get(data["me"], data["me"])
    print(f"{len(hidden)} living people hidden. Notes about others may still mention them: read the page.")
data["kin"] = kinship(data)
for link in data["links"]:
    link["records"] = independent(link.get("docs", []), data["docs"])
for key, doc in data["docs"].items():
    if doc.get("image"):
        picture = Image.open(source.parent / doc["image"]).convert("RGB")
        picture.thumbnail((1400, 1400))
        buffer = io.BytesIO()
        picture.save(buffer, "JPEG", quality=80)
        doc["image"] = "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode()
page = (Path(__file__).resolve().parent.parent / "assets/tree.html").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
page = page.replace("__TITLE__", html.escape(data.get("title", "Our family")))
page = re.sub(r"/\*DATA\*/.*?/\*END\*/", lambda _: payload, page, flags=re.S)
Path(a.output).write_text(page, encoding="utf-8")
print(f"{len(data['people'])} people, {len(data['docs'])} documents -> {a.output} ({len(page) // 1024} KB)")
