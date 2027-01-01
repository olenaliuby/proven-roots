"""Turn a GEDCOM export into family.json.

    python3 SKILL/scripts/gedcom_to_family.py tree.ged my-family/family.json --me "Anna Barvinok"

Imported links get the level "family": a GEDCOM file says what someone typed, not what a document says.
"""
import argparse
import html
import json
import os
import re
from collections import Counter
from datetime import date
from pathlib import Path


def records(text):
    current = None
    for line in text.splitlines():
        m = re.match(r"\s*(\d+)\s+(?:(@[^@]+@)\s+)?(\w+)(?: (.*))?$", line)
        if not m:  # a line break typed inside a note
            if line.strip() and current and current["lines"]:
                level, tag, value = current["lines"][-1]
                current["lines"][-1] = (level, tag, value + "\n" + line.strip())
            continue
        level, ref, tag, value = int(m[1]), m[2], m[3], (m[4] or "").strip()
        if level == 0:
            if current:
                yield current
            current = {"ref": ref, "tag": tag, "lines": []}
            if not ref and value:
                current["tag"] = value
        elif current:
            current["lines"].append((level, tag, value))
    if current:
        yield current


def values(rec, tag):
    return [v for level, t, v in rec["lines"] if level == 1 and t == tag]


def event(rec, tag):
    inside, when, where, seen = False, "", "", False
    for level, t, v in rec["lines"]:
        if level == 1:
            inside = t == tag and not seen
            seen = seen or t == tag
        elif inside and level == 2 and t == "DATE":
            when = v
        elif inside and level == 2 and t == "PLAC":
            where = v
    return seen, when, where


def notes(rec):
    """everything typed as a note, whole: a long note is split over CONC and CONT lines"""
    out, inside = [], False
    for level, t, v in rec["lines"]:
        if level == 1:
            inside = t == "NOTE"
            if inside:
                out.append(v)
        elif inside and t in ("CONC", "CONT"):
            out[-1] += ("\n" if t == "CONT" else "") + v
    return [n for n in (re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", n))).strip() for n in out) if n]


def under(rec, tag, child):
    """the first value of a line that stands below another, such as the married name below NAME"""
    inside = False
    for level, t, v in rec["lines"]:
        if level == 1:
            inside = t == tag
        elif inside and level == 2 and t == child and v:
            return v
    return ""


MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
WORDS = {"uk": {"about": "близько", "before": "до", "after": "після", "Married name": "Прізвище в шлюбі", "Work": "Робота", "Education": "Навчання",
                "Burial": "Поховання", "told": "родинне дерево"}}


def word(w):
    return WORDS.get(a.language, {}).get(w, w)


def tidy(when):
    if a.language == "uk":  # 27 SEP 1969 -> 27.09.1969
        when = re.sub(r"\b(\d{1,2}) ([A-Z]{3}) (\d{4})\b", lambda m: f"{int(m[1]):02}.{MONTHS.index(m[2]) + 1:02}.{m[3]}" if m[2] in MONTHS else m[0], when)
        when = re.sub(r"\b([A-Z]{3}) (\d{4})\b", lambda m: f"{MONTHS.index(m[1]) + 1:02}.{m[2]}" if m[1] in MONTHS else m[0], when)
    when = re.sub(r"^BET (.+) AND (.+)$", r"\1–\2", when)
    for tag, w in (("FROM", ""), ("ABT", "about"), ("EST", "about"), ("CAL", "about"), ("BEF", "before"), ("AFT", "after")):
        when = when.replace(tag + " ", word(w) + " " if w else "")
    return when


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("gedcom")
ap.add_argument("output")
ap.add_argument("--me", required=True, help="name, part of it, or id of the starting person")
ap.add_argument("--force", action="store_true", help="replace an existing file")
ap.add_argument("--language", default="en", help="uk writes dates as 27.09.1969 and labels in Ukrainian")
ap.add_argument("--short-ids", action="store_true", help="@I500031@ becomes 031: the part every id shares is dropped")
ap.add_argument("--undated-unknown", action="store_true", help="do not call someone living only because no date is known")
a = ap.parse_args()
out, kept = Path(a.output), {}
if out.exists() and not a.force:
    old = json.loads(out.read_text(encoding="utf-8"))
    kept = {k: old[k] for k in ("title", "language") if k in old}
    if len(old.get("people", {})) > 1:
        raise SystemExit(f"{out} already has people in it. Use --force to replace it.")

raw = Path(a.gedcom).read_bytes()
encoding = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
if encoding == "utf-8-sig":  # some programs cut a long line in the middle of a letter, so the pieces are joined before reading
    raw = re.sub(rb"\r?\n\s*\d+ CONC ?", b"", raw)
text = raw.decode(encoding, errors="replace")
if "\ufffd" in text:
    print("Some letters could not be read. Export the file again as UTF-8.")
every = [rec["ref"].strip("@") for rec in records(text) if rec["tag"] == "INDI"]
shared = os.path.commonprefix(every) if a.short_ids and len(every) > 1 else ""
short = lambda ref: ref.strip("@")[len(shared):] if ref.strip("@").startswith(shared) else ref.strip("@")
people, families, events, skipped = {}, [], [], Counter()
USED = {"NAME", "SEX", "BIRT", "DEAT", "BURI", "OCCU", "EDUC", "HUSB", "WIFE", "CHIL", "MARR", "DIV", "NOTE", "FAMS", "FAMC", "RIN", "_UID", "_UPD", "CHAN", "REFN"}
for rec in records(text):
    if rec["tag"] in ("INDI", "FAM"):
        skipped.update({t for level, t, _ in rec["lines"] if level == 1 and t not in USED})
    if rec["tag"] == "INDI":
        name = re.sub(r"\s+", " ", (values(rec, "NAME") or ["?"])[0].replace("/", " ")).strip() or "?"
        _, born, place = event(rec, "BIRT")
        dead, died, died_at = event(rec, "DEAT")
        born_at, place = place, event(rec, "RESI")[2]
        year = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", born)
        p = {"name": name, "sex": (values(rec, "SEX") or [""])[0], "born": tidy(born), "died": tidy(died),
             "place": place, "born_at": born_at, "died_at": died_at}
        buried = event(rec, "BURI")
        married = under(rec, "NAME", "_MARNM")
        facts = [["Married name", "" if married == under(rec, "NAME", "SURN") else married], ["Work", ", ".join(values(rec, "OCCU"))], ["Education", ", ".join(values(rec, "EDUC"))],
                 ["Burial", ", ".join(v for v in buried[1:] if v)]]
        p["facts"] = [[word(k), v] for k, v in facts if v]
        p["source_notes"] = notes(rec)
        p = {k: v for k, v in p.items() if v}
        if not dead and (date.today().year - int(year[1]) < 100 if year else not a.undated_unknown):
            p["living"] = True
        elif dead and not died:
            p["died"] = "unknown"
        people[short(rec["ref"])] = p
    elif rec["tag"] == "FAM":
        families.append({t: [short(v) for v in values(rec, t)] for t in ("HUSB", "WIFE", "CHIL")} | {"wed": event(rec, "MARR"), "over": bool(event(rec, "DIV")[0])})
links, couples, placed = [], set(), set()
for f in families:
    parents = list(dict.fromkeys(i for i in f["HUSB"] + f["WIFE"] if i in people))
    if len(parents) == 2 and frozenset(parents) not in couples:
        couples.add(frozenset(parents))
        links.append({"couple": parents, "level": "family"})
    _, when, where = f["wed"]
    if len(parents) == 2 and when:
        events.append({"type": "marriage", "people": parents, "when": tidy(when), **({"place": where} if where else {}),
                       **({"over": True} if f["over"] else {}), "told_by": word("told") if a.language == "uk" else "the imported family tree"})
    for child in f["CHIL"]:
        if child not in people or not parents:
            continue
        if child in placed:
            print(f"{people[child]['name']} has a second set of parents in the file. Only the first was imported.")
            continue
        placed.add(child)
        links.append({"child": child, "parents": parents, "level": "family"})
found = [a.me] if a.me in people else [i for i, p in people.items() if p["name"].lower() == a.me.lower()] or [i for i, p in people.items() if a.me.lower() in p["name"].lower()]
if len(found) != 1:
    raise SystemExit("Give --me more exactly. Found: " + (", ".join(f"{people[i]['name']} ({i})" for i in found[:10]) or "nobody"))
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"title": "Our family", "language": a.language, **kept, "me": found[0], "people": people, "links": links,
                           "docs": {}, "questions": [], "events": events}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(people)} people, {len(families)} families. Starting person: {people[found[0]]['name']}")
print("People without a death record and born under 100 years ago, or undated, are marked as living.")
if skipped:
    print("Not imported, look at these in the GEDCOM file yourself: " + ", ".join(f"{t} ({n})" for t, n in skipped.most_common()))
