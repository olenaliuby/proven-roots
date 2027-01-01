"""Shared logic for family.json: links, and how sure each kinship is.

A person says who someone was. A link says how two people are related, and carries its own proof.
How sure we are that someone is a relative is never typed in: it is the weakest link on the way to them.
"""
import json
import re
from datetime import date
from pathlib import Path

LEVELS = ["question", "likely", "family", "document"]  # weakest first
OPEN = {"question", "likely"}


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for key, empty in (("people", {}), ("links", []), ("docs", {}), ("questions", []), ("events", []), ("siblings", []), ("stories", []), ("photos", [])):
        data.setdefault(key, empty)
    return data


def year(text):
    m = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", str(text or ""))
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
    hidden = {i for i, p in data["people"].items() if maybe_living(p)}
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
    # a story or a photo with nobody named may show someone alive, so it goes too
    for kind in ("stories", "photos"):
        data[kind] = [x for x in data.get(kind, []) if x.get("people") and not hidden & set(x["people"])]
    used = {d for x in [*data["people"].values(), *data["links"], *data["events"], *data["questions"], *data.get("siblings", []), *data.get("stories", [])] for d in x.get("docs", [])}
    data["docs"] = {k: v for k, v in data["docs"].items() if k in used}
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


EVENTS = {"marriage", "christening", "burial", "other"}


def event_people(event, people):
    """Those present, as text: 'Luka Klen (witness)'."""
    return [(people[g["id"]]["name"] if "id" in g else g["name"]) + (f" ({g['role']})" if g.get("role") else "") for g in event.get("present", [])]
