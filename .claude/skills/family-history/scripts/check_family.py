"""Find mistakes in family.json before they reach the tree page.

    python3 SKILL/scripts/check_family.py my-family/family.json
"""
import json
import re
import sys
from pathlib import Path

LEVELS = {"document", "family", "likely", "question"}


def year(text):
    m = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", text or "")
    return int(m[1]) if m else None


def check(data, folder):
    people, docs, bad, warn = data["people"], data.get("docs", {}), [], []
    if data.get("me") not in people:
        return [f"'me' is {data.get('me')!r}, which is not in people"], []
    for i, p in people.items():
        who = f"{p.get('name', '?')} ({i})"
        level = p.get("level")
        if level not in LEVELS:
            bad.append(f"{who}: level must be one of {', '.join(sorted(LEVELS))}")
        if level == "document" and not p.get("docs"):
            bad.append(f"{who}: level is document, but no document is attached")
        if level in ("likely", "question"):
            for key, words in (("missing", "what is missing"), ("settle", "what would settle it")):
                if not p.get(key):
                    bad.append(f"{who}: {level}, but does not say {words}")
        if len(p.get("parents", [])) > 2:
            bad.append(f"{who}: more than two parents")
        for key in ("parents", "partners"):
            for j in p.get(key, []):
                if j not in people:
                    bad.append(f"{who}: {key} points to {j}, who does not exist")
                elif j == i:
                    bad.append(f"{who}: {key} points to the same person")
        for d in p.get("docs", []):
            if d not in docs:
                bad.append(f"{who}: document {d} does not exist")
        born, died = year(p.get("born")), year(p.get("died"))
        if born and died and not 0 <= died - born <= 105:
            warn.append(f"{who}: lived {died - born} years")
        if p.get("living") and p.get("died"):
            bad.append(f"{who}: marked living, but has a death")
        for j in p.get("parents", []):
            b = year(people.get(j, {}).get("born"))
            if born and b and not 14 <= born - b <= 70:
                warn.append(f"{who}: parent {people[j]['name']} was {born - b} at the birth")
    for k, d in docs.items():
        if not d.get("code"):
            bad.append(f"document {k}: no archive code")
        if d.get("image") and not (folder / d["image"]).exists():
            bad.append(f"document {k}: image {d['image']} not found")
    for i in people:
        seen, stack = set(), [i]
        while stack:
            for j in people.get(stack.pop(), {}).get("parents", []):
                if j == i:
                    bad.append(f"{people[i]['name']} ({i}) is their own ancestor")
                    stack = []
                    break
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
    links = {i: set() for i in people}
    for i, p in people.items():
        for j in p.get("parents", []) + p.get("partners", []):
            if j in links:
                links[i].add(j)
                links[j].add(i)
    seen, stack = {data["me"]}, [data["me"]]
    while stack:
        for j in links[stack.pop()] - seen:
            seen.add(j)
            stack.append(j)
    for i in people:
        if i not in seen:
            bad.append(f"{people[i].get('name', '?')} ({i}): not connected to the starting person")
    return bad, warn


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path = Path(sys.argv[1])
    family = json.loads(path.read_text(encoding="utf-8"))
    errors, warnings = check(family, path.parent)
    for line in errors:
        print("ERROR  ", line)
    for line in warnings:
        print("CHECK  ", line)
    print(f"{len(family['people'])} people, {len(family.get('docs', {}))} documents, "
          f"{len(errors)} errors, {len(warnings)} to check")
    sys.exit(bool(errors))
