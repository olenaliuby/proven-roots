"""Build family.json from the GEDCOM import and the research file.

    python3 SKILL/scripts/gedcom_to_family.py tree.ged my-family/gedcom.json --me 001 --force
    python3 SKILL/scripts/merge_research.py my-family/gedcom.json my-family/research.json my-family/family.json

gedcom.json is made again from the export every time and never edited. research.json holds only what the search added.
To change something the GEDCOM file says, research.json must name the old value in "was", so nothing is replaced by accident.
"""
import json
import sys
from pathlib import Path

from family import before
from schema import faults

LISTS = ("links", "events", "stories", "photos", "siblings", "questions", "history", "period", "facts")
OWN = {"people", "left_out", "places", "notes_read", *LISTS, "docs"}


def pair(link):
    return frozenset(link.get("couple") or link.get("parents") or [])


def merge(base, extra):
    wrong, people = [], {i: dict(p) for i, p in base["people"].items()}
    places = extra.get("places", {})
    unread = [i for i, p in people.items() if p.pop("source_notes", None) and i not in extra.get("notes_read", [])]
    for i in extra.get("left_out", {}):
        if people.pop(i, None) is None:
            wrong.append(f"left_out: {i} is not in the GEDCOM file")
    for p in people.values():
        for k in ("born_at", "died_at", "place"):
            if k in p:
                p[k] = places.get(p[k], p[k])
    for i, new in extra.get("people", {}).items():
        new, old = dict(new), people.get(i, {})
        was, facts = new.pop("was", {}), new.pop("facts", [])
        told = {k: v for k, v in old.get("facts", [])}
        for k, v in was.items():
            have = told.get(k[6:]) if k.startswith("facts:") else old.get(k)
            if have != v:
                wrong.append(f"{i}: the GEDCOM file now has {k} = {have!r}, the research was written for {v!r}")
        for k, v in new.items():
            if k in old and old[k] != v and k not in was:
                wrong.append(f"{i}: {k} would replace {old[k]!r}. Name the old value in \"was\"")
        for k, v in facts:
            if k in told and told[k] != v and f"facts:{k}" not in was:
                wrong.append(f"{i}: the fact {k} would replace {told[k]!r}. Name the old value in \"was\"")
        named = {k for k, _ in facts} | {k[6:] for k in was if k.startswith("facts:")}
        facts = [f for f in old.get("facts", []) if f[0] not in named] + facts
        p = {**old, **new, **({"facts": facts} if facts else {})}
        for k in was:  # a value the research shows to be wrong and has nothing to put in its place
            if k not in new and not k.startswith("facts:"):
                p.pop(k, None)
        if p.get("died"):
            p.pop("living", None)
        people[i] = p
    links = extra.get("links", [])
    settled = {l["child"] for l in links if l.get("child") and l["level"] != "question"}
    couples = {pair(l) for l in links if "couple" in l}
    kept = []
    for l in base["links"]:
        side = "parents" if "child" in l else "couple"
        here = [j for j in l[side] if j in people]
        if "child" in l and (l["child"] not in people or l["child"] in settled) or len(here) < (1 if "child" in l else 2) or "couple" in l and pair(l) in couples:
            continue
        kept.append({**l, side: here})
    wed = {frozenset(e["people"]) for e in extra.get("events", []) if e["type"] == "marriage"}
    events = [{**e, **({"place": places.get(e["place"], e["place"])} if "place" in e else {})} for e in base.get("events", [])
              if frozenset(e["people"]) not in wed and all(j in people for j in e["people"])]
    out = {k: v for k, v in base.items() if k not in ("people", "links", "events", "docs", "questions")}
    out.update({k: v for k, v in extra.items() if k not in OWN})
    out.update(people=people, links=kept + links, docs=extra.get("docs", {}), events=events + extra.get("events", []))
    out.update({k: extra.get(k, []) for k in LISTS[2:]})
    if extra.get("start"):  # what the tree held before is counted from the GEDCOM file, never typed in
        out["start"] = {**before(base, set(extra.get("left_out", {}))), **extra["start"]}
    return out, wrong, unread


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    base, extra = (json.loads(Path(f).read_text(encoding="utf-8")) for f in sys.argv[1:3])
    out, wrong, unread = merge(base, extra)
    wrong += list(faults(out))
    if wrong:
        raise SystemExit("Nothing was written. Fix research.json first:\n" + "\n".join(wrong))
    for i in unread:
        print(f"READ    {base['people'][i]['name']} ({i}) has a note in the GEDCOM file. Use it, then add the id to notes_read")
    Path(sys.argv[3]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(base['people'])} from the GEDCOM file - {len(extra.get('left_out', {}))} left out + {len(out['people']) - len(base['people']) + len(extra.get('left_out', {}))} found = {len(out['people'])} people")
