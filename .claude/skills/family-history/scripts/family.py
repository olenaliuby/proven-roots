"""Shared logic for family.json: links, and how sure each kinship is.

A person says who someone was. A link says how two people are related, and carries its own proof.
How sure we are that someone is a relative is never typed in: it is the weakest link on the way to them.
"""
import json
import copy
import re
from datetime import date
from pathlib import Path

LEVELS = ["question", "likely", "family", "document"]  # weakest first
OPEN = {"question", "likely"}


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for key, empty in (("people", {}), ("links", []), ("docs", {}), ("questions", []), ("events", []), ("siblings", []), ("stories", []), ("photos", []), ("history", []), ("period", [])):
        data.setdefault(key, empty)
    return data


def year(text):
    m = re.search(r"(?<!\d)(1[5-9]\d\d|20\d\d)(?!\d)", str(text or ""))
    return int(m[1]) if m else None


def maybe_living(p):
    """Marked living, or no death is known and the birth was under 100 years ago."""
    born = year(p.get("born"))
    return bool(p.get("living")) or (not p.get("died") and born is not None and date.today().year - born < 100)


def independent(doc_ids, docs):
    """Count records, not copies: a copy or an index entry adds nothing to the original."""
    roots = set()
    for d in doc_ids:
        seen = set()
        while docs.get(d, {}).get("copy_of") in docs and d not in seen:
            seen.add(d)
            d = docs[d]["copy_of"]
        roots.add(d)
    return len(roots)


def kinship(data):
    """Return {person: {"level": ..., "via": [link numbers]}} for everyone linked to the starting person.

    Blood comes first: up through parents, then down through children. Only people with no such path are
    judged through marriages. Of several paths the one with the strongest weakest link counts.
    "via" lists the unproven links on that path, the weakest first.
    """
    steps = {}
    for n, link in enumerate(data["links"]):
        rank = LEVELS.index(link["level"])
        if "child" in link:
            for parent in link["parents"]:
                steps.setdefault(link["child"], []).append((parent, "up", rank, n))
                steps.setdefault(parent, []).append((link["child"], "down", rank, n))
        else:
            a, b = link["couple"]
            steps.setdefault(a, []).append((b, "side", rank, n))
            steps.setdefault(b, []).append((a, "side", rank, n))
    for group in data.get("siblings", []):  # known to be brothers and sisters, while their parents are not
        for a in group["people"]:
            steps.setdefault(a, []).extend((b, "beside", LEVELS.index(group["level"]), None) for b in group["people"] if b != a)
    me, result = data["me"], {}
    for blood in (True, False):
        found = {}
        for least in range(len(LEVELS) - 1, -1, -1):
            start = (me, "up")
            came, line = {start: None}, [start]
            for state in line:
                who, phase = state
                for other, way, rank, n in steps.get(who, []):
                    if rank < least or blood and (way == "side" or phase == "down" and way != "down"):
                        continue
                    if not blood and other in result and LEVELS.index(result[other]["level"]) < least:
                        continue  # a relative by marriage is no surer than the blood relatives on the way
                    after = (other, ("down" if way == "beside" else way) if blood else "up")
                    if after not in came:
                        came[after] = (state, n)
                        line.append(after)
                        if other != me and other not in found:
                            path, at = [], after
                            while came[at]:
                                at, used = came[at]
                                if used is not None:
                                    path.append(used)
                            weak = [k for k in reversed(path) if data["links"][k]["level"] in OPEN]
                            weak.sort(key=lambda k: LEVELS.index(data["links"][k]["level"]))
                            found[other] = {"level": LEVELS[least], "via": list(dict.fromkeys(weak))}
        for i, value in found.items():
            result.setdefault(i, value)
    return result


def link_title(link, people):
    name = lambda i: people.get(i, {}).get("name", i)
    if "child" in link:
        return f"{name(link['child'])}, child of {' and '.join(map(name, link['parents']))}"
    return f"{' and '.join(map(name, link['couple']))}, a couple"


def hide_living(data):
    """Remove everything about people who are, or may be, alive. Changes data and returns how many were hidden."""
    long_ago = date.today().year - 100
    old, todo = set(), [i for i, p in data["people"].items() if (year(p.get("born")) or long_ago + 1) <= long_ago]
    todo += [i for e in data["events"] if (year(e.get("when")) or long_ago + 1) <= long_ago for i in e["people"]]
    while todo:  # parents of someone from long ago lived long ago too
        i = todo.pop()
        if i not in old:
            old.add(i)
            todo += [j for k in data["links"] if k.get("child") == i for j in k["parents"]]
    hidden = {i for i, p in data["people"].items() if maybe_living(p) or not p.get("died") and not year(p.get("born")) and i not in old}
    for i in hidden:
        data["people"][i] = {"name": "Living person", "living": True}
    # a link to a living person keeps its shape only: the reasons and records may describe them
    for link in data["links"]:
        if hidden & {link.get("child"), *link.get("parents", []), *link.get("couple", [])}:
            for k in set(link) - {"child", "parents", "couple"}:
                del link[k]
            link["level"] = "family"
    # an event stays only if no living person is in it, and names nobody who may be alive
    data["events"] = [e for e in data["events"] if not hidden & set(e["people"])]
    for e in data["events"]:
        recent = date.today().year - (year(e.get("when")) or date.today().year) < 100
        e["present"] = [g for g in e.get("present", []) if (g["id"] not in hidden if "id" in g else not recent)]
        if not e.get("docs"):  # what relatives told may describe them
            for k in ("text", "weather"):
                e.pop(k, None)
        e.pop("told_by", None)
    for group in data.get("siblings", []):
        if hidden & set(group["people"]):
            for k in ("docs", "told_by"):
                group.pop(k, None)
    data["questions"] = [q for q in data["questions"] if not hidden & set(q.get("people", []))]
    for h in data.get("history", []):
        h["lives"] = [x for x in h.get("lives", []) if not hidden & set(x["people"])]
        for x in h["lives"]:  # who told it may be alive
            x.pop("told_by", None)
    for z in data.get("map", {}).get("places", []):
        z["people"] = [i for i in z.get("people", []) if i not in hidden]
    for z in data.get("stories", []):  # who told it may be alive, and it still has to read as something told
        if z.get("told_by"):
            z["told_by"] = "рідні" if data.get("language") == "uk" else "a relative"
    # a story or a photo with nobody named may show someone alive, so it goes too
    for kind in ("stories", "photos"):
        data[kind] = [x for x in data.get(kind, []) if x.get("people") and not hidden & set(x["people"])]
    data["docs"] = cited(data)
    data["lines"] = {i: name for i, name in data.get("lines", {}).items() if i not in hidden}
    for p in data["people"].values():
        p.pop("not_same", None)
    # the keys can be names too, so replace them everywhere
    key = {i: f"living-{n}" for n, i in enumerate(sorted(hidden), 1)}
    data["people"] = {key.get(i, i): p for i, p in data["people"].items()}
    for link in data["links"]:
        for k in ("parents", "couple"):
            if k in link:
                link[k] = [key.get(j, j) for j in link[k]]
        if "child" in link:
            link["child"] = key.get(link["child"], link["child"])
    for group in data.get("siblings", []):
        group["people"] = [key.get(j, j) for j in group["people"]]
    data["me"] = key.get(data["me"], data["me"])
    return len(hidden)


def cited(data):
    """The records somebody or something on the page still refers to."""
    items = [*data["people"].values(), *(x for kind in ("links", "events", "questions", "siblings", "stories") for x in data.get(kind, [])), *(x for h in data.get("history", []) for x in h.get("lives", []))]
    used = {d for x in items for d in x.get("docs", [])}
    return {k: v for k, v in data["docs"].items() if k in used}


def without_inlaws(data):
    """Take the parents and wider family of people who married in off the page. Spouses and all their children stay.
    Changes data and returns the names taken off."""
    parents, children, partners, siblings = {}, {}, {}, {}

    def tie(where, a, others):
        where.setdefault(a, set()).update(set(others) - {a})
    for link in data["links"]:
        if "child" in link:
            tie(parents, link["child"], link["parents"])
            for j in link["parents"]:
                tie(children, j, [link["child"]])
        for j in link.get("parents") or link["couple"]:
            tie(partners, j, link.get("parents") or link["couple"])
    for group in data.get("siblings", []):
        for j in group["people"]:
            tie(siblings, j, group["people"])

    def reach(first, *kinds):
        found, todo = set(first), list(first)
        while todo:
            i = todo.pop()
            new = {j for kind in kinds for j in kind.get(i, ())} - found
            found |= new
            todo += new
        return found
    me, people = data["me"], data["people"]
    hidden = reach([me], parents, children, partners, siblings) - reach(reach([me], parents, siblings), children, partners)
    for link in data["links"]:
        if "child" in link:
            link["parents"] = [j for j in link["parents"] if j not in hidden]
    data["links"] = [k for k in data["links"] if not hidden & {k.get("child"), *k.get("couple", [])} and k.get("parents", True)]
    for e in (e for e in data["events"] if e.get("present")):  # a witness stays by name
        e["present"] = [{**{k: v for k, v in g.items() if k != "id"}, "name": people[g["id"]]["name"]} if g.get("id") in hidden else g for g in e["present"]]
    lives = [x for h in data.get("history", []) for x in h.get("lives", [])]
    for x in [*lives, *data.get("map", {}).get("places", []), *(x for kind in ("events", "stories", "photos", "siblings", "questions") for x in data.get(kind, []))]:
        if hidden & set(x.get("people", [])):
            x["people"] = [j for j in x["people"] if j not in hidden]
            x["gone"] = not x["people"]
    for h in data.get("history", []):
        h["lives"] = [x for x in h.get("lives", []) if not x.pop("gone", False)]
    for kind in ("events", "stories", "photos", "siblings", "questions"):
        data[kind] = [x for x in data.get(kind, []) if not x.pop("gone", False) and (kind != "siblings" or len(x["people"]) > 1)]
    for z in data.get("map", {}).get("places", []):
        z.pop("gone", None)
    names = [people.pop(i)["name"] for i in list(people) if i in hidden]
    if names:
        data["docs"] = cited(data)
    data["lines"] = {i: name for i, name in data.get("lines", {}).items() if i not in hidden}
    return names


def before(base, left_out=(), date_=""):
    """What the GEDCOM file held about the starting person's own family before the search, counted the way the page counts it now.
    People without a name still connect the others, but are not counted."""
    data = {"docs": {}, **copy.deepcopy(base)}
    for k in ("events", "stories", "photos", "siblings", "questions"):
        data.setdefault(k, [])
    without_inlaws(data)
    people, parents, near = data["people"], {}, {}
    for link in data["links"]:
        who = [link["child"], *link["parents"]] if "child" in link else link["couple"]
        if "child" in link:
            parents.setdefault(link["child"], set()).update(link["parents"])
        for i in who:
            near.setdefault(i, set()).update(who)
    me = data["me"]
    seen, todo = {me}, [me]
    while todo:
        new = near.get(todo.pop(), set()) - seen
        seen |= new
        todo += new
    named = {i for i, p in people.items() if i not in left_out and re.search(r"\w", p["name"])}
    seen &= named
    depth, todo = {}, [(me, 0)]
    while todo:
        i, n = todo.pop()
        for j in parents.get(i, ()):
            if j not in depth:
                depth[j] = n + 1
                todo.append((j, n + 1))
    depth = {i: n for i, n in depth.items() if i in seen}
    years = [y for y in (year(people[i].get("born")) for i in depth) if y]
    out = {"date": date_, "people": len(seen), "dated": sum(bool(year(people[i].get("born")) or year(people[i].get("died"))) for i in seen),
           "parents": sum(len(parents.get(i, set()) & named) > 1 for i in seen), "weddings": sum(e["type"] == "marriage" and bool(year(e.get("when"))) and set(e["people"]) <= seen for e in data["events"]),
           "ancestors": len(depth), "back": max(depth.values(), default=0), "earliest": min(years, default=None)}
    return {k: v for k, v in out.items() if v is not None}


def relatives(data, levels=LEVELS):
    """{person: {"parents": [], "partners": [], "children": []}}, using only links of the given levels."""
    out = {i: {"parents": [], "partners": [], "children": []} for i in data["people"]}

    def add(i, kind, j):
        if j != i and j not in out[i][kind]:
            out[i][kind].append(j)
    for link in data["links"]:
        if link["level"] not in levels:
            continue
        pair = link.get("couple") or link["parents"]
        for a in pair:
            for b in pair:
                add(a, "partners", b)
            if "child" in link:
                add(link["child"], "parents", a)
                add(a, "children", link["child"])
    # two parents of one child on separate links are partners as well
    for i in out:
        for a in out[i]["parents"]:
            for b in out[i]["parents"]:
                if not any(x["level"] == "question" and x.get("child") == i and {a, b} & set(x["parents"]) for x in data["links"]):
                    add(a, "partners", b)
    return out


def event_people(event, people):
    """Those present, as text: 'Luka Klen (witness)'."""
    return [(people[g["id"]]["name"] if "id" in g else g["name"]) + (f" ({g['role']})" if g.get("role") else "") for g in event.get("present", [])]
