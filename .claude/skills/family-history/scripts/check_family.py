"""Find mistakes in family.json before they reach the tree page, and show which open link matters most.

    python3 SKILL/scripts/check_family.py my-family/family.json
"""
import re
import sys
from collections import Counter
from pathlib import Path

from family import EVENTS, LEVELS, OPEN, kinship, link_title, load, maybe_living, year


def check(data, folder):
    people, docs, links, bad, warn = data["people"], data["docs"], data["links"], [], []
    if data.get("me") not in people:
        return [f"'me' is {data.get('me')!r}, which is not in people"], []
    for i, p in people.items():
        who = f"{p.get('name', '?')} ({i})"
        for key in ("parents", "partners", "level"):
            if key in p:
                bad.append(f"{who}: '{key}' belongs in a link, not on the person")
        for d in p.get("docs", []):
            if d not in docs:
                bad.append(f"{who}: document {d} does not exist")
        if p.get("photo") and not (folder / p["photo"]).exists():
            bad.append(f"{who}: photo {p['photo']} not found")
        born, died = year(p.get("born")), year(p.get("died"))
        if born and died and not 0 <= died - born <= 105:
            warn.append(f"{who}: lived {died - born} years")
        if p.get("living") and p.get("died"):
            bad.append(f"{who}: marked living, but has a death")
        elif maybe_living(p) and not p.get("living"):
            warn.append(f"{who}: may be alive. Add \"living\": true, or a death, even if it is \"unknown\"")

    broken, pairs, accepted, above = False, Counter(), {}, {}
    for n, link in enumerate(links):
        two = "child" in link
        ends = [link["child"], *link.get("parents", [])] if two else link.get("couple", [])
        if two == ("couple" in link) or len(ends) < 2 or not two and len(ends) != 2:
            bad.append(f"link {n + 1}: needs either a child with parents, or a couple of two")
            broken = True
            continue
        who = link_title(link, people)
        lost = [i for i in ends if i not in people]
        level = link.get("level")
        if lost or len(set(ends)) != len(ends):
            bad.append(f"{who}: {'nobody is called ' + ', '.join(lost) if lost else 'the same person twice'}")
            broken = True
        if level not in LEVELS:
            bad.append(f"{who}: level must be one of {', '.join(LEVELS)}")
            broken = True
        if level == "document" and not link.get("docs"):
            bad.append(f"{who}: level is document, but no document is attached to the link")
        if level in OPEN:
            for key, words in (("missing", "what is missing"), ("settle", "what would settle it")):
                if not link.get(key):
                    bad.append(f"{who}: {level}, but does not say {words}")
        for d in link.get("docs", []):
            if d not in docs:
                bad.append(f"{who}: document {d} does not exist")
        if lost:
            continue
        for other in link["parents"] if two else [ends[1]]:
            pairs[(two, ends[0], other) if two else (two, *sorted(ends))] += 1
        if two:
            for j in link["parents"]:
                above.setdefault(ends[0], set()).add(j)
                if level != "question":
                    accepted.setdefault(ends[0], set()).add(j)
                b, c = year(people[j].get("born")), year(people[ends[0]].get("born"))
                if b and c and not 14 <= c - b <= 70:
                    warn.append(f"{who}: {people[j]['name']} was {c - b} at the birth")
    for (_, a, b), n in pairs.items():
        if n > 1:
            bad.append(f"{people[a]['name']} and {people[b]['name']}: the same link is written {n} times")
    for i, found in accepted.items():
        if len(found) > 2:
            bad.append(f"{people[i]['name']} ({i}): more than two parents. Rival candidates must be 'question'")

    for n, e in enumerate(data.get("events", []), 1):
        who = f"event {n} ({e.get('title') or e.get('type')}, {e.get('when', 'no date')})"
        if e.get("type") not in EVENTS:
            bad.append(f"{who}: type must be one of {', '.join(sorted(EVENTS))}")
        if e.get("type") == "other" and not e.get("title"):
            bad.append(f"{who}: needs a title")
        lost = [i for i in [*e.get("people", []), *(g["id"] for g in e.get("present", []) if "id" in g)] if i not in people]
        if lost or not e.get("people"):
            bad.append(f"{who}: {'nobody is called ' + ', '.join(lost) if lost else 'names no people'}")
        if any("id" not in g and not g.get("name") for g in e.get("present", [])):
            bad.append(f"{who}: someone present has neither a name nor an id")
        for d in e.get("docs", []):
            if d not in docs:
                bad.append(f"{who}: document {d} does not exist")
        if not e.get("docs") and not e.get("told_by"):
            bad.append(f"{who}: says nothing about how it is known. Add docs or told_by")
        if e.get("weather") and not (e["weather"].get("text") and e["weather"].get("source")):
            bad.append(f"{who}: weather needs both a text and a source")
        for i in [] if lost else e.get("people", []):
            when, born, died = year(e.get("when")), year(people[i].get("born")), year(people[i].get("died"))
            if when and born and when < born + (14 if e.get("type") == "marriage" else 0) or when and died and when > died + 1:
                warn.append(f"{who}: does not fit the life of {people[i]['name']}, {people[i].get('born', '?')} to {people[i].get('died', '?')}")

    for n, group in enumerate(data.get("siblings", []), 1):
        who = f"siblings {n}"
        lost = [i for i in group.get("people", []) if i not in people]
        if lost or len(group.get("people", [])) < 2:
            bad.append(f"{who}: {'nobody is called ' + ', '.join(lost) if lost else 'needs two people or more'}")
            broken = True
        if group.get("level") not in ("family", "document"):
            bad.append(f"{who}: level must be family or document. An unproven one belongs in a link to a parent")
            broken = True
        if not group.get("told_by") and not group.get("docs"):
            bad.append(f"{who}: says nothing about how it is known. Add docs or told_by")
    for kind, needs in (("stories", ("title", "text")), ("photos", ("title", "image"))):
        for n, x in enumerate(data.get(kind, []), 1):
            who = f"{kind} {n} ({x.get('title', 'no title')})"
            bad += [f"{who}: no {key}" for key in needs if not x.get(key)]
            bad += [f"{who}: nobody is called {i}" for i in x.get("people", []) if i not in people]
            if kind == "stories" and not x.get("told_by") and not x.get("docs"):
                bad.append(f"{who}: says nothing about how it is known. Add docs or told_by")
            if kind == "stories" and not x.get("people"):
                bad.append(f"{who}: names no people")
            if x.get("image") and not (folder / x["image"]).exists():
                bad.append(f"{who}: image {x['image']} not found")
    for h in data.get("history", []):
        if not h["source"].get("url", "").startswith("https://"):
            bad.append(f"history {h['title']}: the source needs a link")
        for x in h.get("lives", []):
            bad += [f"history {h['title']}: nobody is called {i}" for i in x["people"] if i not in people]
            bad += [f"history {h['title']}: document {d} does not exist" for d in x.get("docs", []) if d not in docs]
            if not x["people"] or not x.get("docs") and not x.get("told_by"):
                bad.append(f"history {h['title']}: \"{x['text'][:40]}\" names nobody or says nothing about how it is known")
    map_ = data.get("map", {})
    names = [z["name"] for z in map_.get("places", [])]
    for z in map_.get("places", []):
        bad += [f"map, {z['name']}: nobody is called {i}" for i in z.get("people", []) if i not in people]
        bad += [f"map, {z['name']}: document {d} does not exist" for d in z.get("docs", []) if d not in docs]
    sheet = [map_["sheet"]] if map_.get("sheet") else []
    bad += [f"map, old sheet: a pin for {n}, which is not among the places" for s in sheet for n in s["pins"] if n not in names]
    for z in [*data.get("period", []), *sheet]:
        if not (folder / z["image"]).exists():
            bad.append(f"{z['title']}: image {z['image']} not found")
        if not z["source"].get("url", "").startswith("https://"):
            bad.append(f"{z['title']}: the source needs a link")
        if z.get("place") and z["place"] not in names:
            bad.append(f"{z['title']}: {z['place']} is not among the places on the map")
    for kind in ("questions", "siblings", "stories"):
        for n, x in enumerate(data.get(kind, []), 1):
            bad += [f"{kind} {n}: document {d} does not exist" for d in x.get("docs", []) if d not in docs]
    for i, p in people.items():
        if any(not (isinstance(f, list) and len(f) == 2 and all(isinstance(x, str) and x for x in f)) for f in p.get("facts", [])):
            bad.append(f"{p.get('name', '?')} ({i}): each fact is a pair, [\"label\", \"text\"]")

    codes, spoken = {}, data.get("translate", ["uk"])
    for k, d in docs.items():
        if not d.get("code"):
            bad.append(f"document {k}: no archive code")
        if d.get("image") and not (folder / d["image"]).exists():
            bad.append(f"document {k}: image {d['image']} not found")
        if d.get("page") and not (folder / d["page"]).exists():
            bad.append(f"document {k}: page {d['page']} not found")
        if not d.get("copy_of"):
            lacks = [words for key, words in (("image", "a screenshot"), ("transcript", "the full transcript")) if not d.get(key)]
            lacks += [f"a translation ({x})" for x in spoken if x != d.get("language") and not d.get("translation", {}).get(x)]
            if lacks:
                warn.append(f"document {k}: still needs {', '.join(lacks)}")
        seen, at = {k}, d.get("copy_of")
        while at in docs and at not in seen:
            seen.add(at)
            at = docs[at].get("copy_of")
        if at is not None:
            bad.append(f"document {k}: copy_of {'goes in a circle' if at in seen else at + ' does not exist'}")
        if d.get("code") and not d.get("copy_of"):
            if d["code"] in codes:
                warn.append(f"documents {codes[d['code']]} and {k} have the same code. Is one a copy_of the other?")
            codes.setdefault(d["code"], k)
    ids, born = list(people), {i: re.search(r"\d{4}", p.get("born") or "") for i, p in people.items()}
    for n, i in enumerate(ids):
        for j in ids[n + 1:]:
            one, two = people[i].get("name", ""), people[j].get("name", "")
            apart = abs(int(born[i][0]) - int(born[j][0])) if born[i] and born[j] else None
            kin = set(above.get(i, ())) & set(above.get(j, ()))
            if apart is not None and one and one == two and (apart == 0 or apart <= 5 and kin) and j not in people[i].get("not_same", []) and i not in people[j].get("not_same", []):
                warn.append(f"{one} ({i}) and ({j}): same name and nearly the same birth year. One person written twice? If not, add \"not_same\": [\"{j}\"] to {i}")
    for i in people:
        seen, stack = set(), list(above.get(i, ()))
        while stack:
            j = stack.pop()
            if j not in seen:
                seen.add(j)
                stack += above.get(j, ())
        if i in seen:
            bad.append(f"{people[i]['name']} ({i}) is their own ancestor")
    if not broken:
        kin = kinship(data)
        for i in people:
            if i != data["me"] and i not in kin:
                warn.append(f"{people[i].get('name', '?')} ({i}): not linked to the starting person, so shown only in the list of people")
    return bad, warn


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path = Path(sys.argv[1])
    family = load(path)
    errors, warnings = check(family, path.parent)
    for line in errors:
        print("ERROR  ", line)
    for line in warnings:
        print("CHECK  ", line)
    if not errors:
        kin = kinship(family)
        depend = Counter(n for k in kin.values() for n in k["via"])
        for n, count in sorted(depend.items(), key=lambda x: -x[1]):
            link = family["links"][n]
            print(f"OPEN    {link_title(link, family['people'])}: {link['level']}. {count} people depend on it")
        total = Counter(k["level"] for k in kin.values())
        print("Kinship: " + ", ".join(f"{total[v]} {v}" for v in reversed(LEVELS)))
    print(f"{len(family['people'])} people, {len(family['links'])} links, {len(family['docs'])} documents, "
          f"{len(errors)} errors, {len(warnings)} to check")
    sys.exit(bool(errors))
