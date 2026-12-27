"""Find mistakes in family.json before they reach the tree page, and show which open link matters most.

    python3 SKILL/scripts/check_family.py my-family/family.json
"""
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
