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
    for key, empty in (("people", {}), ("links", []), ("docs", {}), ("questions", [])):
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
    me, result = data["me"], {}
    for blood in (True, False):
        found = {}
        for least in range(len(LEVELS) - 1, -1, -1):
            start = (me, "up")
            came, line = {start: None}, [start]
            for state in line:
                who, phase = state
                for other, way, rank, n in steps.get(who, []):
                    if rank < least or blood and (way == "side" or phase == "down" and way == "up"):
                        continue
                    after = (other, way if blood else "up")
                    if after not in came:
                        came[after] = (state, n)
                        line.append(after)
                        if other != me and other not in found:
                            path, at = [], after
                            while came[at]:
                                at, used = came[at]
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
