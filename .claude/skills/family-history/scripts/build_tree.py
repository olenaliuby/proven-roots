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

from PIL import Image, ImageOps

from check_family import check
from family import hide_living, independent, kinship, load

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
    print(f"{hide_living(data)} living people hidden. Notes about others may still mention them: read the page.")
data["kin"] = kinship(data)
for link in data["links"]:
    link["records"] = independent(link.get("docs", []), data["docs"])


def inside(path, size):
    picture = ImageOps.exif_transpose(Image.open(source.parent / path)).convert("RGB")
    picture.thumbnail((size, size))
    buffer = io.BytesIO()
    picture.save(buffer, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode()


for doc in data["docs"].values():
    doc.pop("page", None)  # the whole page stays on this computer
    if doc.get("image"):
        doc["image"] = inside(doc["image"], 1400)
for person in data["people"].values():
    if person.get("photo"):
        person["photo"] = inside(person["photo"], 480)
page = (Path(__file__).resolve().parent.parent / "assets/tree.html").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
page = page.replace("__TITLE__", html.escape(data.get("title", "Our family")))
page = re.sub(r"/\*DATA\*/.*?/\*END\*/", lambda _: payload, page, flags=re.S)
Path(a.output).write_text(page, encoding="utf-8")
print(f"{len(data['people'])} people, {len(data['docs'])} documents -> {a.output} ({len(page) // 1024} KB)")
