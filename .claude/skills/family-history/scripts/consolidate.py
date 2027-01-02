"""Add everything the search found to the original GEDCOM file, without losing a line of it.

    python3 SKILL/scripts/consolidate.py tree.ged my-family/family.json my-family/export/tree.ged
        [--photos DIR]      saved copies of the photos, named by the program's photo number (P500011.jpg). Links in a
                            GEDCOM file expire within days, so the copies go to export/photos and the file points to them
        [--images DIR]      where the images of family.json are, if not beside it; they are copied too
        [--same ID=ID]      the first person is a second copy of the second: keep one

People keep the ids they had, so photos, sources and notes of the original program stay with them. People the page
leaves out stay in the file. A corrected value goes first and the old one is kept beside it. Afterwards the script
compares the two files and names every original line that is no longer there.
"""
import argparse
import json
import os
import re
import shutil
import tempfile
from collections import Counter
from pathlib import Path

from export import gedcom

LINE = re.compile(r"\s*(\d+) (?:(@[^@\s]+@) )?([A-Za-z_]\w*)(?: (.*))?$", re.S)


def read(path):
    raw = Path(path).read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        text = re.sub(r"\r?\n\s*\d+ CONC ?", "", raw.decode("utf-16"))
    else:
        text = re.sub(rb"\r?\n\s*\d+ CONC ?", b"", raw).decode("utf-8-sig", errors="replace")
    records, stack = [], []
    for line in re.split(r"\r?\n", text):
        m = LINE.match(line)
        if not m:  # a line break typed inside a note
            if line.strip() and stack:
                stack[-1]["v"] += "\n" + line
            continue
        level, node = int(m[1]), {"ref": m[2], "t": m[3], "v": m[4] or "", "k": []}
        if node["t"] == "CONT":
            stack[level - 1]["v"] += "\n" + node["v"]
            continue
        del stack[level:]
        (stack[-1]["k"] if level else records).append(node)
        stack.append(node)
    return records


def write(records, path):
    out = []

    def put(node, level):
        first, *rest = node["v"].split("\n")
        for n, part in enumerate([first, *rest]):
            head = f"{level} {node['ref'] + ' ' if node['ref'] else ''}{node['t']}" if not n else f"{level + 1} CONT"
            bits = [""]
            while part:  # never cut beside a space: programs drop spaces at the ends of lines
                k = min(180, len(part))
                while k < len(part) and k > 1 and " " in part[k - 1:k + 1]:
                    k -= 1
                bits.append(part[:k])
                part = part[k:]
            bits = bits[1:] or bits
            out.append(f"{head} {bits[0]}" if bits[0] else head)
            out.extend(f"{level + 1} CONC {b}" for b in bits[1:])
        for k in node["k"]:
            put(k, level + 1)
    for r in records:
        put(r, 0)
    Path(path).write_text("\ufeff" + "\n".join(out) + "\n", encoding="utf-8")


def kids(node, *tags):
    return [k for k in node["k"] if k["t"] in tags]


def new(tag, value="", *k):
    return {"ref": None, "t": tag, "v": value, "k": list(k)}


def bare(name):
    return re.sub(r"\s+", " ", name.replace("/", " ")).strip()


def add_person(old, fresh, said):
    """Fresh is the same person as our export writes them."""
    names, name = kids(old, "NAME"), kids(fresh, "NAME")[0]
    if not names:
        old["k"].insert(0, name)
    elif bare(names[0]["v"]) != bare(name["v"]):
        before, parts = names[0]["v"], kids(names[0], "GIVN", "SURN")
        names[0]["v"], names[0]["k"] = name["v"], [k for k in names[0]["k"] if k not in parts]
        if bare(before):
            old["k"].insert(old["k"].index(names[0]) + 1, new("NAME", before, new("TYPE", "aka"), *parts))
            said.append(f"{bare(before)} -> {bare(name['v'])}")
    old["k"] += kids(fresh, "NAME")[1:]
    have = {k["v"] for n in kids(old, "NAME") for k in kids(n, "_MARNM")}
    for k in kids(name, "_MARNM"):
        if k["v"] not in have:
            kids(old, "NAME")[0]["k"].append(k)
    for tag in ("BIRT", "DEAT"):
        mine, its = kids(old, tag), kids(fresh, tag)
        if not its:
            continue
        if not mine:
            old["k"].append(its[0])
            continue
        for part in ("DATE", "PLAC"):
            a, b = kids(mine[0], part), kids(its[0], part)
            if b and not (a and a[0]["v"]):
                mine[0]["k"] = [b[0], *[k for k in mine[0]["k"] if k not in a]]
                mine[0]["v"] = "" if part == "DATE" else mine[0]["v"]
            elif b and part == "DATE" and re.sub("^(FROM|EST) ", lambda m: {"EST": "ABT "}.get(m[1], ""), a[0]["v"]) != b[0]["v"]:
                mine[0]["k"].append(new("NOTE", f"Earlier in this file: {a[0]['v']}"))
                said.append(f"{bare(name['v'])}: {tag} {a[0]['v']} -> {b[0]['v']}")
                a[0]["v"] = b[0]["v"]
            elif b and part == "PLAC" and a[0]["v"] != b[0]["v"]:
                mine[0]["k"].append(new("NOTE", f"Place on the family page: {b[0]['v']}"))
    for tag in ("SEX", "OCCU", "EDUC", "RESI"):
        have = {k["v"] for k in kids(old, tag)}
        old["k"] += [k for k in kids(fresh, tag) if not have or tag in ("OCCU", "EDUC") and k["v"] not in have]
    old["k"] += [k for k in fresh["k"] if k["t"] in ("CHR", "BURI", "EVEN", "NOTE", "SOUR")]
    have = {Path(f["v"]).name: o for o in kids(old, "OBJE") for f in kids(o, "FILE")}
    for o in kids(fresh, "OBJE"):  # a photo that is already there gets the title we gave it
        mine, title = have.get(Path(kids(o, "FILE")[0]["v"]).name), kids(o, "TITL")
        if mine and title and title[0]["v"] not in {k["v"] for k in kids(mine, "TITL")}:
            mine["k"].append(new("NOTE", title[0]["v"]) if kids(mine, "TITL") else title[0])
    old["k"] += [o for o in kids(fresh, "OBJE") if Path(kids(o, "FILE")[0]["v"]).name not in have and (not have or kids(o, "TITL"))]  # the page's cropped portrait is not needed beside the photo itself


def local_photos(base, folder, to):
    """Point every photo to a saved copy. The old link is kept beside it."""
    saved, without = {p.stem: p for p in Path(folder).iterdir() if p.is_file()}, set()
    for o in (o for r in base for o in kids(r, "OBJE")):
        number = "".join(k["v"] for k in kids(o, "_PHOTO_RIN")).split(":")[-1]
        for f in kids(o, "FILE"):
            if number in saved:
                (to / "photos").mkdir(parents=True, exist_ok=True)
                shutil.copy2(saved[number], to / "photos" / saved[number].name)
                o["k"].append(new("_URL", f["v"]))
                f["v"] = f"photos/{saved[number].name}"
            elif f["v"].startswith("http"):
                without.add(number or f["v"])
    return without


def consolidate(original, data, out, photos=None, images=None, same=()):
    base, out = read(original), Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    without = local_photos(base, photos, out.parent) if photos else set()
    people = [r for r in base if r["t"] == "INDI"]
    lead = os.path.commonprefix([r["ref"] for r in people]) if len(people) > 1 else ""
    if "\ufffd" in str(base):
        raise SystemExit("Some letters in this file could not be read, and they would be lost. Export it again as UTF-8.")
    said = [f"no saved copy of photo {n}" for n in sorted(without)]
    full = lambda i: next(r["ref"] for r in people if r["ref"].strip("@") == i or r["ref"][len(lead):].strip("@") == i)
    for twin, kept in same:
        a, b = full(twin), full(kept)
        base = [r for r in base if r["ref"] != a]
        for r in base:
            if r["t"] == "FAM":
                r["k"] = [k for k in r["k"] if k["v"] != a]
        said.append(f"{a} was a second copy of {b}")
    ids = {}
    for r in people:
        for name in (r["ref"].strip("@"), r["ref"][len(lead):].strip("@")):
            if name in data["people"]:
                ids[name] = r["ref"]
    with tempfile.TemporaryDirectory() as d:
        gedcom(data, Path(d) / "ours.ged", ids=ids)
        ours = read(Path(d) / "ours.ged")
    at = {r["ref"]: r for r in base if r["ref"]}
    end = base.pop() if base[-1]["t"] == "TRLR" else new("TRLR")
    for r in ours:
        if r["t"] == "INDI" and r["ref"] in at:
            add_person(at[r["ref"]], r, said)
        elif r["t"] in ("INDI", "SOUR", "OBJE") and r["ref"]:
            base.append(r)
    used, page = set(), set(ids.values())
    spouses = lambda f: {k["v"] for k in kids(f, "HUSB", "WIFE")}
    children = lambda f: {k["v"] for k in kids(f, "CHIL")}
    theirs, fresh = [r for r in base if r["t"] == "FAM"], [r for r in ours if r["t"] == "FAM"]
    where = {c: f["ref"] for f in fresh for c in children(f)}
    pairs = sorted(((len(children(a) & children(b)) * 3 + len(spouses(a) & spouses(b)) * 2, n, m) for n, a in enumerate(theirs) for m, b in enumerate(fresh)
                    if (spouses(a) & page) <= spouses(b) and (spouses(a) & page or children(a) & children(b))), key=lambda x: (-x[0], x[1], x[2]))
    match, done = {}, set()
    for score, n, m in pairs:
        if score and n not in done and m not in used:
            match[m] = n
            done.add(n)
            used.add(m)
    name = {fresh[m]["ref"]: theirs[n]["ref"] for m, n in match.items()}
    for m, b in enumerate(fresh):
        if m not in match:
            base.append(b)
            continue
        a = theirs[match[m]]
        for k in kids(b, "HUSB", "WIFE"):
            if k["v"] not in spouses(a):
                nameless = [s for s in kids(a, k["t"]) if s["v"] not in page]
                if kids(a, k["t"]) and nameless:
                    said.append(f"{k['v']} takes the place of the nameless {nameless[0]['v']} in {a['ref']}")
                    nameless[0]["v"] = k["v"]
                else:
                    a["k"].append(k)
        a["k"] += [k for k in kids(b, "CHIL") if k["v"] not in children(a)]
        for w in kids(b, "MARR"):
            mine = kids(a, "MARR")
            if not mine:
                a["k"].append(w)
            elif w["k"]:
                tags = {k["t"] for k in mine[0]["k"] if k["v"]}
                mine[0]["k"] += [k for k in w["k"] if k["t"] not in tags - {"NOTE", "SOUR"}]
        a["k"] += kids(b, "NOTE", "SOUR") + ([] if kids(a, "DIV") else kids(b, "DIV"))
    for f in theirs:  # a child the search gave to other parents leaves the old family
        for c in kids(f, "CHIL"):
            new_home = where.get(c["v"])
            if new_home and name.get(new_home, new_home) != f["ref"]:
                f["k"].remove(c)
                said.append(f"{c['v']} moves from {f['ref']} to {name.get(new_home, new_home)}")
    families = [r for r in base if r["t"] == "FAM"]
    free = Counter()
    for f in families:
        if f["ref"] in at and f is not at[f["ref"]]:
            while f"@NF{free['n']}@" in at:
                free["n"] += 1
            f["ref"] = f"@NF{free['n']}@"
            free["n"] += 1
    for r in (r for r in base if r["t"] == "INDI"):  # the links from people to families are written again from the families
        kept = [k for k in r["k"] if k["t"] not in ("FAMS", "FAMC")]
        r["k"] = kept + [new("FAMS", f["ref"]) for f in families if r["ref"] in spouses(f)] + [new("FAMC", f["ref"]) for f in families if r["ref"] in children(f)]
    order = {"HEAD": 0, "SUBM": 1, "INDI": 2, "FAM": 3, "SOUR": 4, "OBJE": 5}
    base.sort(key=lambda r: order.get(r["t"], 6))
    for f in (f for r in base for o in [r, *kids(r, "OBJE")] if o["t"] == "OBJE" for f in kids(o, "FILE")):
        if images and (Path(images) / f["v"]).is_file():
            (out.parent / f["v"]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(Path(images) / f["v"], out.parent / f["v"])
    write([*base, end], out)
    return said


def missing(before, after):
    """Every line of the first file that the second does not have, record by record."""
    def lines(node, path=""):
        p = f"{path}{node['t']}"
        yield p, node["v"].strip()
        for k in node["k"]:
            yield from lines(k, p + ".")
    there = {}
    for r in read(after):
        found = there[r["ref"] or r["t"]] = Counter(lines(r))
        for (path, value), n in list(found.items()):
            if path.endswith("._URL"):
                found[path[:-4] + "FILE", value] += n
    for r in read(before):
        for (path, value), n in (Counter(lines(r)) - there.get(r["ref"] or r["t"], Counter())).items():
            yield r["ref"] or r["t"], path, value


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ("original", "family", "out"):
        ap.add_argument(a)
    ap.add_argument("--photos")
    ap.add_argument("--images")
    ap.add_argument("--same", action="append", default=[])
    a = ap.parse_args()
    if Path(a.original).resolve() == Path(a.out).resolve():
        raise SystemExit("The original is never written over. Name another file.")
    data = json.loads(Path(a.family).read_text(encoding="utf-8"))
    for line in consolidate(a.original, data, a.out, a.photos, a.images or Path(a.family).parent, [x.split("=") for x in a.same]):
        print("CHANGED", line)
    gone = list(missing(a.original, a.out))
    for ref, path, value in gone:
        print("GONE   ", ref, path, value[:100])
    made = read(a.out)
    lost = {f["v"] for r in made for o in [r, *kids(r, "OBJE")] if o["t"] == "OBJE" for f in kids(o, "FILE") if not f["v"].startswith("http") and not (Path(a.out).parent / f["v"]).is_file()}
    for f in sorted(lost):
        print("NO FILE", f)
    print(f"{sum(r['t'] == 'INDI' for r in read(a.original))} -> {sum(r['t'] == 'INDI' for r in made)} people. Original lines not kept as they were: {len(gone)}")
