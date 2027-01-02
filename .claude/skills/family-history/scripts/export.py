"""Take the family file somewhere else: another genealogy program, Obsidian, or paper.

    python3 SKILL/scripts/export.py gedcom   my-family/family.json my-family/tree.ged
    python3 SKILL/scripts/export.py obsidian my-family/family.json "PATH/TO/VAULT/Family"
    python3 SKILL/scripts/export.py report   my-family/family.json my-family/report.html

--hide-living  leave out everything about people who are, or may be, alive
--proven       GEDCOM only: leave out links marked "likely" as well

GEDCOM has no place for doubt, so a link in question is written as a note and never as a parent.
Obsidian notes keep whatever you wrote outside the marked block.
The report is one page to print, or to save as PDF from the browser.
"""
import argparse
import base64
import html
import io
import re
import shutil
from datetime import date
from pathlib import Path

from check_family import check
from family import LEVELS, OPEN, event_people, hide_living, kinship, link_title, load, relatives

WORDS = {
    "en": {"born": "Born", "died": "Died", "place": "Place", "also": "Also written", "parents": "Parents", "partners": "Partners", "children": "Children",
           "sure": "Kinship", "me": "starting person", "none": "not linked yet", "document": "proven by a document", "family": "confirmed by family", "likely": "likely", "question": "in question",
           "proof": "How we know", "life": "Life", "marriage": "Marriage", "christening": "Christening", "burial": "Burial", "present": "Present", "weather": "Weather", "told": "Told by", "julian": "Julian calendar", "transcript": "Transcript", "translation": "Translation", "open": "Open questions", "why": "Why it is open", "fits": "What fits", "missing": "What is missing", "settle": "What would settle it",
           "people": "People", "others": "Other relatives", "sources": "Sources", "made": "Made on", "copy": "a copy of", "note": "Note", "gen": ["Starting person", "Parents", "Grandparents", "Great-grandparents"], "more": "Ancestors, generation",
           "counts": "{people} people, {docs} sources, {open} open questions"},
    "uk": {"born": "Народження", "died": "Смерть", "place": "Місце", "also": "Інше написання", "parents": "Батьки", "partners": "Подружжя", "children": "Діти",
           "sure": "Спорідненість", "me": "від цієї людини", "none": "ще не пов'язано", "document": "доведено документом", "family": "підтвердила родина", "likely": "ймовірно", "question": "під питанням",
           "proof": "Звідки відомо", "life": "Життя", "marriage": "Шлюб", "christening": "Хрещення", "burial": "Поховання", "present": "Були присутні", "weather": "Погода", "told": "Розповідь", "julian": "за старим стилем", "transcript": "Повний текст", "translation": "Переклад", "open": "Відкриті питання", "why": "Чому під питанням", "fits": "Що збігається", "missing": "Чого бракує", "settle": "Що вирішить",
           "people": "Люди", "others": "Інші родичі", "sources": "Джерела", "made": "Складено", "copy": "копія запису", "note": "Примітка", "gen": ["Від кого починаємо", "Батьки", "Діди й баби", "Прадіди й прабаби"], "more": "Предки, покоління",
           "counts": "Людей: {people}. Джерел: {docs}. Відкритих питань: {open}"},
}
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def listed(value):
    return value if isinstance(value, list) else [value] if value else []


def questions(data):
    """Everything still open: unproven links first, then other questions."""
    return [dict(k, title=link_title(k, data["people"])) for k in data["links"] if k["level"] in OPEN] + data["questions"]


def full_text(doc, t):
    """The transcript and each translation, with a heading."""
    return ([(t["transcript"], doc["transcript"])] if doc.get("transcript") else []) + [(f"{t['translation']} ({k})", v) for k, v in doc.get("translation", {}).items()]


def event_lines(e, t, people):
    """One event as a list of plain lines: what, when and where first, then the details."""
    others = " + ".join(people[i]["name"] for i in e["people"])
    when = e.get("when", "") + (f" ({t['julian']})" if e.get("calendar") == "julian" else "")
    weather = e.get("weather")
    return [f"{e.get('title') or t[e['type']]}: " + ", ".join(x for x in (when, e.get("place"), others) if x),
            *(f"{t[k]}: {v}" for k, v in (("present", ", ".join(event_people(e, people))), ("weather", weather and f"{weather['text']} [{weather['source']}]"), ("told", e.get("told_by"))) if v),
            *([e["text"]] if e.get("text") else [])]


# ---------- GEDCOM 5.5.1

def ged_date(text):
    """'about 1905' -> 'ABT 1905'. Anything a program could misread stays as a phrase in brackets."""
    t = re.sub(r"\s+", " ", str(text)).strip()
    sign = ""
    for words, tag in ((r"about|around|circa|ca?\.|abt|близько|бл\.|біля", "ABT "), (r"before|bef|до", "BEF "), (r"after|aft|після", "AFT ")):
        m = re.match(rf"(?:{words})\s+", t, re.I)
        if m:
            sign, t = tag, t[m.end():]
            break
    m = re.fullmatch(r"(\d{4})\s*[-\u2013]\s*(\d{4})", t)
    if m and sign in ("", "ABT "):
        return f"BET {m[1]} AND {m[2]}"
    day = month = None
    if re.fullmatch(r"\d{4}", t):
        return sign + t
    if m := re.fullmatch(r"(\d{4})-(\d\d)(?:-(\d\d))?", t):
        year, month, day = m[1], int(m[2]), m[3]
    elif m := re.fullmatch(r"(?:(\d{1,2})\.)?(\d{1,2})\.(\d{4})", t):
        day, month, year = m[1], int(m[2]), m[3]
    elif m := re.fullmatch(r"(?:(\d{1,2}) )?([A-Za-z]{3,9})\.? (\d{4})", t):
        day, year = m[1], m[3]
        month = MONTHS.index(m[2][:3].upper()) + 1 if m[2][:3].upper() in MONTHS else None
    if not month or not 1 <= month <= 12 or day and not 1 <= int(day) <= 31:
        return f"({text})"
    return f"{sign}{int(day)} {MONTHS[month - 1]} {year}" if day else f"{sign}{MONTHS[month - 1]} {year}"


FATHERS = re.compile(r"(?:івна|ївна|овна|евна|ович|евич|йович|ич|ична)$", re.I)
LABELS = {"Married name": "_MARNM", "Прізвище в шлюбі": "_MARNM", "Work": "OCCU", "Робота": "OCCU", "Education": "EDUC", "Навчання": "EDUC", "Освіта": "EDUC"}


def ged_name(p):
    """'Anna (Hanna) Test' -> 'Anna (Hanna) /Test/'. A patronymic, a remark after a comma and a bracket are not surnames."""
    name, last = re.sub(r"\s+", " ", p["name"].split(",")[0]).strip(), p.get("surname")
    if last and last in name:
        return re.sub(r"\s+", " ", name.replace(last, f"/{last}/", 1))
    words = name.rsplit(" ", 1)
    if "," in p["name"] and len(words) == 1 and re.search("name|ім.я", p["name"].split(",")[1]):
        return f"/{name}/"
    return "{} /{}/".format(*words) if len(words) == 2 and name != "Living person" and not words[1].endswith(")") and not FATHERS.search(words[1]) else name


def gedcom(data, out, proven=False, ids=None):
    people, docs = data["people"], data["docs"]
    mark = "NEW" if ids else ""  # added to somebody else's file, our numbers must not meet theirs
    pid = {i: (ids or {}).get(i, f"@{mark}I{n}@") for n, i in enumerate(people, 1)}
    sid = {i: f"@{mark}S{n}@" for n, i in enumerate(docs, 1)}
    lines = []

    def put(level, tag, text="", ref=""):
        first, *rest = str(text).replace("\r", "").replace("@", "@@").split("\n")
        for n, part in enumerate([first, *rest]):
            bits = [part[k:k + 180] for k in range(0, len(part), 180)] or [""]
            for k, bit in enumerate(bits):
                lead = f"{level} {ref + ' ' if ref else ''}{tag}" if not n and not k else f"{level + 1} {'CONC' if k else 'CONT'}"
                lines.append(f"{lead} {bit}".rstrip() if not k and len(bits) == 1 else f"{lead} {bit}")

    def point(level, tag, ref):
        lines.append(f"{level} {tag} {ref}")

    def cite(level, ids, quality=None):
        for d in ids:
            point(level, "SOUR", sid[d])
            put(level + 1, "PAGE", docs[d]["code"])
            if quality is not None:
                put(level + 1, "QUAY", quality)

    def picture(level, file, title=""):
        put(level, "OBJE")
        put(level + 1, "FORM", Path(file).suffix[1:].lower().replace("jpeg", "jpg"))
        put(level + 1, "FILE", file)
        if title:
            put(level + 1, "TITL", title)

    def happened(e):
        if e.get("when"):
            when = ged_date(e["when"])
            if e.get("calendar") == "julian" and re.match(r"\d", when):
                lines.append(f"2 DATE @#DJULIAN@ {when}")
            else:
                put(2, "DATE", when)
        if e.get("place"):
            put(2, "PLAC", e["place"])
        put(2, "NOTE", "\n".join(event_lines(e, WORDS["en"], people)))
        cite(2, e.get("docs", []))

    def reasons(z):
        """What speaks for it, what speaks against it, and what would settle it."""
        return "".join(f"\n{WORDS['en'].get(k, k.capitalize())}: {' '.join(listed(z[k]))}" for k in ("why", "fits", "against", "missing", "settle") if z.get(k))
    good = {"document", "family"} | (set() if proven else {"likely"})
    families, notes = {}, {i: [] for i in people}
    for link in data["links"]:
        if link["level"] not in good:
            told = f"{WORDS['en'][link['level']].capitalize()}, not a fact: {link_title(link, people)}." + reasons(link)
            for i in [link["child"]] if "child" in link else link["couple"]:
                notes[i].append(told)
    for q in data.get("questions", []):
        for i in q["people"]:
            notes[i].append(f"Open question: {q['title']}{reasons(q)}")
    for h in data.get("history", []):
        for x in h.get("lives", []):
            for i in x["people"]:
                told = "" if not x.get("level") else f"\n{WORDS['en'][x['level']].capitalize()}, not a fact."
                notes[i].append(f"{h['when']}, {h['title']}: {x['text']}{told}" + (f"\n{x['told_by']}" if x.get("told_by") else ""))
    above = {}
    for link in data["links"]:
        if "child" in link and link["level"] in good:
            above.setdefault(link["child"], []).append(link)
    for child, links in above.items():
        family = families.setdefault(frozenset(p for k in links for p in k["parents"]), {"children": [], "links": []})
        family["children"].append((child, links))
    for link in data["links"]:
        if "couple" in link and link["level"] in good:
            families.setdefault(frozenset(link["couple"]), {"children": [], "links": []})["links"].append(link)
    fid = {pair: f"@{mark}F{n}@" for n, pair in enumerate(families, 1)}
    put(0, "HEAD")
    put(1, "SOUR", "family-history-skill")
    put(1, "DATE", ged_date(date.today().isoformat()))
    put(1, "SUBM")
    lines[-1] += " @U1@"
    put(1, "GEDC")
    put(2, "VERS", "5.5.1")
    put(2, "FORM", "LINEAGE-LINKED")
    put(1, "CHAR", "UTF-8")
    put(0, "SUBM", ref="@U1@")
    put(1, "NAME", data.get("title", "Our family"))
    for i, p in people.items():
        put(0, "INDI", ref=pid[i])
        facts = [(LABELS.get(k), k, v) for k, v in p.get("facts", [])]
        put(1, "NAME", ged_name(p))
        for tag, _, v in facts:
            if tag == "_MARNM":
                put(2, tag, v)
        if p.get("also"):
            put(1, "NAME", p["also"])
            put(2, "TYPE", "aka")
        if p.get("sex"):
            put(1, "SEX", p["sex"])
        if p.get("born") or p.get("born_at"):
            put(1, "BIRT")
            if p.get("born"):
                put(2, "DATE", ged_date(p["born"]))
            if p.get("born_at"):
                put(2, "PLAC", p["born_at"])
        if p.get("died"):
            put(1, "DEAT", "Y" if p["died"] == "unknown" else "")
            if p["died"] != "unknown":
                put(2, "DATE", ged_date(p["died"]))
            if p.get("died_at"):
                put(2, "PLAC", p["died_at"])
        for tag, _, v in facts:
            if tag in ("OCCU", "EDUC"):
                put(1, tag, v)
        if p.get("place"):  # "place" says where someone is known from, which is not proof of a birthplace
            put(1, "RESI")
            put(2, "PLAC", p["place"])
        for pair, f in families.items():
            if any(i == c for c, _ in f["children"]):
                point(1, "FAMC", fid[pair])
            if i in pair:
                point(1, "FAMS", fid[pair])
        for e in data["events"]:
            if i in e["people"] and not (e["type"] == "marriage" and frozenset(e["people"]) in families):
                put(1, {"christening": "CHR", "burial": "BURI"}.get(e["type"], "EVEN"))
                if e["type"] in ("marriage", "other"):
                    put(2, "TYPE", e.get("title") or "Marriage")
                happened(e)
        tales = ["\n".join([z["title"], *listed(z["text"]), *([z["told_by"]] if z.get("told_by") else [])]) for z in data.get("stories", []) if i in z["people"]]
        for text in [p.get("note"), *(f"{k}: {v}" for tag, k, v in facts if not tag), *tales, *notes[i]]:
            if text:
                put(1, "NOTE", text)
        cite(1, p.get("docs", []))
        if p.get("photo"):
            picture(1, p["photo"])
        for z in data.get("photos", []):
            if i in z["people"]:
                picture(1, z["image"], z.get("title"))
    for pair, f in families.items():
        put(0, "FAM", ref=fid[pair])
        tags = ["HUSB", "WIFE"]
        for i in sorted(pair, key=lambda i: ({"M": 0, "F": 2}.get(people[i].get("sex"), 1), list(people).index(i))):
            tag = "WIFE" if people[i].get("sex") == "F" and "WIFE" in tags else tags[0] if tags else "HUSB"
            if tag in tags:
                tags.remove(tag)
            point(1, tag, pid[i])
        for child, _ in f["children"]:
            point(1, "CHIL", pid[child])
        for e in data["events"]:
            if e["type"] == "marriage" and frozenset(e["people"]) == pair:
                put(1, "MARR")
                happened(e)
                if e.get("over"):
                    put(1, "DIV", "Y")
        for link in f["links"] + [k for _, ks in f["children"] for k in ks]:
            put(1, "NOTE", f"{link_title(link, people)}: {WORDS['en'][link['level']]}{reasons(link)}")
            cite(1, link.get("docs", []), 3 if link["level"] == "document" else 1)
    for i, d in docs.items():
        put(0, "SOUR", ref=sid[i])
        put(1, "TITL", d["title"])
        for text in (d["code"], d.get("url"), d.get("copy_of") and "A copy of: " + docs[d["copy_of"]]["title"]):
            if text:
                put(1, "NOTE", text)
        if d.get("transcript") or d.get("text"):
            put(1, "TEXT", d.get("transcript") or d["text"])
        for language, text in d.get("translation", {}).items():
            put(1, "NOTE", f"Translation ({language}): {text}")
        if d.get("image"):
            picture(1, d["image"], d["title"])
    for n, z in enumerate((z for z in data.get("photos", []) if not z["people"]), 1):  # a picture of nobody in particular still belongs to the file
        put(0, "OBJE", ref=f"@{mark}M{n}@")
        put(1, "FILE", z["image"])
        put(2, "FORM", Path(z["image"]).suffix[1:].lower().replace("jpeg", "jpg"))
        put(2, "TITL", z["title"])
    put(0, "TRLR")
    Path(out).write_text("\ufeff" + "\n".join(lines) + "\n", encoding="utf-8")
    left = sum(k["level"] not in good for k in data["links"])
    print(f"{len(people)} people, {len(families)} families, {len(docs)} sources -> {out}. {left} unproven links are notes only.")


# ---------- Obsidian

START, END = "%% from the family file: edits inside this block are replaced %%", "%% end of the family file %%"


def obsidian(data, folder, source):
    t, people, docs = WORDS[data["language"]], data["people"], data["docs"]
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    kin, near, taken = kinship(data), relatives(data, set(LEVELS) - {"question"}), {}
    names = {}
    for i, p in people.items():
        plain = re.sub(r'[\\/:*?"<>|#^\[\]]', " ", p["name"]).strip(" .") or i
        names[i] = plain
        taken.setdefault(plain.lower(), []).append(i)
    for group in taken.values():
        if len(group) > 1:  # namesakes get their years, so that nobody is merged
            for n, i in enumerate(group, 1):
                when = re.sub(r'[\\/:*?"<>|#^\[\]]', " ", people[i].get("born") or "")
                same = [j for j in group if (people[j].get("born") or "") == (people[i].get("born") or "")]
                names[i] += f" ({when})" if when and len(same) == 1 else f" ({n})"
    link = lambda i: f"[[{names[i]}]]"
    kept = []

    def save(name, head, body):
        path, block = folder / f"{name}.md", f"{START}\n{body.strip()}\n{END}"
        if path.exists():
            old = path.read_text(encoding="utf-8")
            if START not in old or END not in old:
                kept.append(path.name)
                return
            before, rest = old.split(START, 1)
            path.write_text(before + block + rest.split(END, 1)[1], encoding="utf-8")
        else:
            path.write_text(f"{head}{block}\n\n", encoding="utf-8")

    def proof(d):
        doc = docs[d]
        out = f"- {doc['title']}. {doc['code']}" + (f". [{t['copy']}: {docs[doc['copy_of']]['title']}]" if doc.get("copy_of") else "") + (f". [Link]({doc['url']})" if doc.get("url") else "")
        if doc.get("text"):
            out += "\n  > " + doc["text"].replace("\n", "\n  > ")
        for name, text in full_text(doc, t):
            out += f"\n\n  **{name}**\n  > " + text.replace("\n", "\n  > ")
        if doc.get("image"):
            (folder / "proofs").mkdir(exist_ok=True)
            shutil.copy2(source / doc["image"], folder / "proofs" / Path(doc["image"]).name)
            out += f"\n  ![[proofs/{Path(doc['image']).name}]]"
        return out

    def open_point(q):
        return f"### {q['title']}\n\n" + "".join(f"- {t[k]}: {'; '.join(listed(q[k]))}\n" for k in ("why", "fits", "missing", "settle") if q.get(k))
    for i, p in people.items():
        sure = t["me"] if i == data["me"] else t[kin[i]["level"]] if i in kin else t["none"]
        rows = [(t[k], p.get(k)) for k in ("born", "died", "place", "also")] + [(t[k], ", ".join(map(link, near[i][k]))) for k in ("parents", "partners", "children")] + [(t["sure"], sure)]
        body = "\n".join(f"- **{k}:** {v}" for k, v in rows if v)
        if p.get("note"):
            body += "\n\n" + p["note"]
        life = [e for e in data["events"] if i in e["people"]]
        if life:
            body += f"\n\n## {t['life']}\n\n" + "\n".join("- " + "\n  ".join(event_lines(e, t, people)) for e in life)
        mine = [k for k in data["links"] if i in (k.get("child"), *k.get("couple", []))]
        used = list(dict.fromkeys(p.get("docs", []) + [d for k in mine + life for d in k.get("docs", [])]))
        if used:
            body += f"\n\n## {t['proof']}\n\n" + "\n".join(map(proof, used))
        asks = [dict(k, title=link_title(k, people)) for k in mine if k["level"] in OPEN] + [q for q in data["questions"] if i in q.get("people", [])]
        if asks:
            body += f"\n\n## {t['open']}\n\n" + "\n".join(map(open_point, asks))
        save(names[i], "---\ntags: [family]\n---\n\n", body)
    title = re.sub(r'[\\/:*?"<>|#^\[\]]', " ", data.get("title", "Our family")).strip()
    save(f"_ {title}", "", f"## {t['people']}\n\n" + "\n".join(f"- {link(i)} {p.get('born', '')}".rstrip() for i, p in sorted(people.items(), key=lambda x: x[1]["name"]))
         + f"\n\n## {t['open']}\n\n" + "\n".join(map(open_point, questions(data))))
    print(f"{len(people)} notes -> {folder}")
    if kept:
        print("Left alone, because these notes were not made by this script: " + ", ".join(kept))


# ---------- a report to print

CSS = """@page{size:A4;margin:18mm 16mm}*{box-sizing:border-box}body{font:11pt/1.5 Georgia,'Times New Roman',serif;color:#1a1a1a;max-width:178mm;margin:12mm auto;padding:0 5mm}
h1{font-size:26pt;font-weight:400;margin:0}h2{font-size:16pt;font-weight:400;border-bottom:1px solid #999;padding-bottom:2mm;margin:12mm 0 4mm;break-after:avoid}h3{font-size:12pt;margin:0}
.p{break-inside:avoid;margin:0 0 5mm}.p p,.p ul{margin:0}.s{color:#555;font-size:9.5pt}sup{font-size:7.5pt}ol{padding-left:7mm}li{margin-bottom:2.5mm;overflow-wrap:anywhere}
figure{break-inside:avoid;margin:6mm 0}img{max-width:100%;max-height:190mm;border:1px solid #bbb}figcaption{font-size:9pt;color:#555}a{color:inherit}@media print{body{margin:0;max-width:none;padding:0}}"""


def report(data, out, source):
    from PIL import Image
    t, people, docs, e = WORDS[data["language"]], data["people"], data["docs"], html.escape
    kin, near = kinship(data), relatives(data, set(LEVELS) - {"question"})
    number = {d: n for n, d in enumerate(docs, 1)}
    marks = lambda ids: "".join(f"<sup>[{number[d]}]</sup>" for d in ids)

    def person(i):
        p = people[i]
        sure = "" if i == data["me"] else t[kin[i]["level"]] if i in kin else t["none"]
        facts = ". ".join(f"{t[k]}: {e(p[k])}" for k in ("born", "died", "place", "also") if p.get(k))
        near_ = "".join(f"<p>{t[k]}: {e(', '.join(people[j]['name'] for j in near[i][k]))}</p>" for k in ("parents", "partners", "children") if near[i][k])
        proofs = list(dict.fromkeys(p.get("docs", []) + [d for k in data["links"] if k.get("child") == i or i in k.get("couple", []) for d in k.get("docs", [])] + [d for x in data["events"] if i in x["people"] for d in x.get("docs", [])]))
        near_ += "".join(f"<p>{'<br>'.join(map(e, event_lines(x, t, people)))}</p>" for x in data["events"] if i in x["people"])
        return f"<div class=p><h3>{e(p['name'])}{marks(proofs)}</h3><p>{facts}</p>{near_}" + (f"<p>{e(p['note'])}</p>" if p.get("note") else "") + (f"<p class=s>{t['sure']}: {sure}</p>" if sure else "") + "</div>"
    parts, seen, line, n = [], set(), [data["me"]], 0
    while line:
        title = t["gen"][n] if n < len(t["gen"]) else f"{t['more']} {n}"
        parts.append(f"<h2>{title}</h2>" + "".join(map(person, line)))
        seen |= set(line)
        line, n = [j for j in dict.fromkeys(j for i in line for j in near[i]["parents"]) if j not in seen], n + 1
    rest = sorted((i for i in people if i not in seen), key=lambda i: people[i]["name"])
    if rest:
        parts.append(f"<h2>{t['others']}</h2>" + "".join(map(person, rest)))
    asks = questions(data)
    if asks:
        parts.append(f"<h2>{t['open']}</h2>" + "".join(f"<div class=p><h3>{e(q['title'])}</h3>" + "".join(f"<p>{t[k]}: {e('; '.join(listed(q[k])))}</p>" for k in ("why", "fits", "missing", "settle") if q.get(k)) + "</div>" for q in asks))
    if docs:
        parts.append(f"<h2>{t['sources']}</h2><ol>" + "".join(f"<li>{e(d['title'])}. {e(d['code'])}" + (f" ({t['copy']} [{number[d['copy_of']]}])" if d.get("copy_of") else "") + (f"<br><span class=s>{e(d['url'])}</span>" if d.get("url") else "") + (f"<br>{e(d['text'])}" if d.get("text") else "") + "".join(f"<br><i>{e(n)}:</i> {e(x)}" for n, x in full_text(d, t)) + "</li>" for d in docs.values()) + "</ol>")
    for i, d in docs.items():
        if d.get("image"):
            picture, buffer = Image.open(source / d["image"]).convert("RGB"), io.BytesIO()
            picture.thumbnail((1600, 1600))
            picture.save(buffer, "JPEG", quality=82)
            parts.append(f"<figure><img alt='{e(d['title'], quote=True)}' src='data:image/jpeg;base64,{base64.b64encode(buffer.getvalue()).decode()}'><figcaption>[{number[i]}] {e(d['title'])}. {e(d['code'])}</figcaption></figure>")
    title = e(data.get("title", "Our family"))
    counts = t["counts"].format(people=len(people), docs=len(docs), open=len(asks))
    Path(out).write_text(f"<!DOCTYPE html><html lang={data['language']}><meta charset=utf-8><meta name=viewport content='width=device-width'><title>{title}</title><style>{CSS}</style><h1>{title}</h1><p class=s>{t['made']} {date.today().isoformat()}. {counts}</p>{''.join(parts)}</html>", encoding="utf-8")
    print(f"{len(people)} people -> {out}. Open it in a browser and print, or save as PDF.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("format", choices=["gedcom", "obsidian", "report"])
    ap.add_argument("family")
    ap.add_argument("output")
    ap.add_argument("--hide-living", action="store_true")
    ap.add_argument("--proven", action="store_true")
    a = ap.parse_args()
    data, source = load(a.family), Path(a.family).parent
    errors, _ = check(data, source)
    if errors:
        raise SystemExit("Fix family.json first:\n" + "\n".join(errors))
    data["language"] = data.get("language") if data.get("language") in WORDS else "en"
    if a.hide_living:
        print(f"{hide_living(data)} living people hidden. Notes about others may still mention them: read the result.")
    if a.format == "gedcom":
        gedcom(data, a.output, a.proven)
    elif a.format == "obsidian":
        obsidian(data, a.output, source)
    else:
        report(data, a.output, source)
