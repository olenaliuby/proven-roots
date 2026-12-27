"""Build the tree page: one HTML file with the data and the proof images inside.

    python3 SKILL/scripts/build_tree.py my-family/family.json my-family/tree.html [--hide-living]

--hide-living removes names, dates, places, notes and documents of living people.
"""
import argparse
import base64
import html
import io
import json
import re
from pathlib import Path

from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("family")
ap.add_argument("output")
ap.add_argument("--hide-living", action="store_true")
a = ap.parse_args()
source = Path(a.family)
data = json.loads(source.read_text(encoding="utf-8"))
data.setdefault("docs", {})
data.setdefault("questions", [])
if a.hide_living:
    hidden = {i for i, p in data["people"].items() if p.get("living")}
    for i in hidden:
        p = data["people"][i]
        data["people"][i] = {k: p[k] for k in ("parents", "partners", "living") if k in p} | {
            "name": "Living person", "level": "family"}
    used = {d for p in data["people"].values() for d in p.get("docs", [])}
    data["docs"] = {k: v for k, v in data["docs"].items() if k in used}
    data["questions"] = [q for q in data["questions"] if not hidden & set(q.get("people", []))]
    # the keys can be names too, so replace them everywhere
    key = {i: f"living-{n}" for n, i in enumerate(sorted(hidden), 1)}
    data["people"] = {key.get(i, i): p for i, p in data["people"].items()}
    for p in data["people"].values():
        for k in ("parents", "partners"):
            if k in p:
                p[k] = [key.get(j, j) for j in p[k]]
    data["me"] = key.get(data["me"], data["me"])
    print(f"{len(hidden)} living people hidden. Notes about others may still mention them: read the page.")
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
