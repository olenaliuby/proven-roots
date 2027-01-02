"""Build the tree page from family.json: one HTML file, or a page and its data apart.

    python3 SKILL/scripts/build_tree.py my-family/family.json my-family/tree.html [--hide-living] [--link-images FOLDER]
    python3 SKILL/scripts/build_tree.py my-family/family.json my-family/site/index.html --split

--link-images photos keeps the pictures as files in my-family/photos/ beside the page, for a large tree. Move the two together.
--split is for a page on the web. index.html is only the look and the behaviour, tree-data.json beside it holds the family, and photos/
holds the pictures. A changed fact changes tree-data.json and never the page. Such a page does not open from a disk: a browser needs a web address.
--hide-living removes names, dates, places, notes and documents of people who are, or may be, alive.
"""
import argparse
import base64
import html
import io
import json
import re
from pathlib import Path

from check_family import check
from family import hide_living, independent, kinship, load, without_inlaws

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("family")
ap.add_argument("output")
ap.add_argument("--hide-living", action="store_true")
ap.add_argument("--link-images", metavar="FOLDER")
ap.add_argument("--split", action="store_true")
a = ap.parse_args()
if a.split:
    a.link_images = a.link_images or "photos"
source = Path(a.family)
data = load(source)
errors, _ = check(data, source.parent)
if errors:
    raise SystemExit("Fix family.json first:\n" + "\n".join(errors))
names = without_inlaws(data)
if names:
    print("In-laws, kept in the files and not on the page:", ", ".join(names))
if a.hide_living:
    print(f"{hide_living(data)} living people hidden. Notes about others may still mention them: read the page.")
data["kin"] = kinship(data)
for link in data["links"]:
    link["records"] = independent(link.get("docs", []), data["docs"])


folder = Path(a.output).parent / (a.link_images or "")
if a.link_images:
    folder.mkdir(parents=True, exist_ok=True)
used = {}


def opened(path):
    """Only pictures need Pillow, so a first tree of names is built without installing anything."""
    try:
        from PIL import Image
    except ImportError:
        raise SystemExit(f"{path} is a picture, and pictures need Pillow. SKILL.md says how to install it.")
    return Image.open(source.parent / path)


def upright(path):
    picture = opened(path)
    from PIL import ImageOps
    return ImageOps.exif_transpose(picture)


def beside(path, size):
    """Write the picture into the folder and return its address from the page."""
    if path not in used:
        name = re.sub(r"[^\w.-]+", "-", Path(path).with_suffix(".jpg").name)
        while name in used.values():
            name = "x" + name
        used[path] = name
        if (folder / name).resolve() == (source.parent / path).resolve():
            raise SystemExit(f"{path} is your original, and the page would write a small copy over it. Put the page in a folder of its own, such as my-family/site/index.html.")
        picture = opened(path)
        if picture.format == "JPEG" and max(picture.size) <= size * 1.15 and not picture.getexif():
            data_ = (source.parent / path).read_bytes()  # small enough, and with no camera or place data inside
        else:
            data_ = base64.b64decode(inside(path, size).split(",", 1)[1])
        (folder / name).write_bytes(data_)
    return f"{folder.name}/{used[path]}"


def inside(path, size):
    picture = upright(path).convert("RGB")
    picture.thumbnail((size, size))
    buffer = io.BytesIO()
    picture.save(buffer, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode()


def measure(item):
    """The page keeps the place of a picture before it has loaded, so that the text under it does not jump."""
    item["size"] = list(upright(item["image"]).size)


for doc in data["docs"].values():
    doc.pop("page", None)  # the whole page stays on this computer
    if doc.get("image"):
        measure(doc)
        doc["image"] = (beside if a.link_images else inside)(doc["image"], 1400)
for photo in data["photos"]:
    measure(photo)
    photo["image"] = (beside if a.link_images else inside)(photo["image"], 1400)
sheet = data.get("map", {}).get("sheet")
for picture_ in [*data["period"], *([sheet] if sheet else [])]:
    measure(picture_)
    picture_["image"] = (beside if a.link_images else inside)(picture_["image"], 2000 if picture_ is sheet else 1100)
for person in data["people"].values():
    if person.get("photo"):
        person["photo"] = (beside if a.split else inside)(person["photo"], 480)
assets = Path(__file__).resolve().parent.parent / "assets"
if isinstance(data.get("map", {}).get("outline"), str):  # the name of a country made with outline.py
    data["map"]["outline"] = json.loads((assets / "outlines" / (data["map"]["outline"] + ".json")).read_text(encoding="utf-8"))
page, css, js = ((assets / f"tree.{kind}").read_text(encoding="utf-8") for kind in ("html", "css", "js"))
page = page.replace("/*CSS*/", css).replace("/*JS*/", js)
if a.split:
    # one record on each line, so that one fact can be found and changed without touching the rest
    rows = lambda v: ("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(x, ensure_ascii=False)}" for k, x in v.items()) + "\n}" if isinstance(v, dict)
                      else "[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in v) + "\n]" if isinstance(v, list) else json.dumps(v, ensure_ascii=False))
    (Path(a.output).parent / "tree-data.json").write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {rows(v)}" for k, v in data.items()) + "\n}\n", encoding="utf-8")
    payload = 'await fetch("tree-data.json").then(r => { if (!r.ok) throw r.status; return r.json(); }).catch(e => { document.querySelector("main").textContent = "The family data did not load. Open this page at its web address, not from a disk."; throw e; })'
    page = page.replace("<script>", '<script type="module">')
else:
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
page = page.replace("__TITLE__", html.escape(data.get("title", "Our family")))
page = re.sub(r"/\*DATA\*/.*?/\*END\*/", lambda _: payload, page, flags=re.S)
Path(a.output).write_text(page, encoding="utf-8")
if a.link_images:
    stale = sorted({p.name for p in folder.glob("*.jpg")} - set(used.values()))
    if stale:
        print(f"{len(stale)} older pictures in {folder} are not used by this page. Delete them before you share the folder: " + ", ".join(stale))
print(f"{len(data['people'])} people, {len(data['docs'])} documents -> {a.output} ({len(page) // 1024} KB)")
