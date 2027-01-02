"""python3 -m unittest discover tests"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / ".claude/skills/family-history/scripts"
sys.path.insert(0, str(SCRIPTS))
from check_family import check  # noqa: E402
from family import hide_living, independent, kinship, load, maybe_living  # noqa: E402

OPEN = {"missing": "a record", "settle": "a birth"}


def family(*links, docs=None, **people):
    names = {i for l in links for i in [l.get("child"), *l.get("parents", []), *l.get("couple", [])] if i}
    return {"title": "t", "language": "en", "me": "me", "people": {i: {k: v for k, v in {"name": i, "died": "unknown", **people.get(i, {})}.items() if v is not None} for i in names},
            "links": list(links), "docs": docs or {}, "questions": []}


def child(c, *parents, level="document", **k):
    return {"child": c, "parents": list(parents), "level": level, "docs": ["d"] if level == "document" else [], **k}


class Kinship(unittest.TestCase):
    def test_the_whole_branch_follows_its_weakest_link(self):
        f = family(child("me", "dad"), child("dad", "grandpa", level="likely", **OPEN), child("grandpa", "old"), child("uncle", "grandpa"))
        k = kinship(f)
        self.assertEqual([k[i]["level"] for i in ("dad", "grandpa", "old", "uncle")], ["document", "likely", "likely", "likely"])
        self.assertEqual(k["old"]["via"], [1])
        f["links"][1]["level"] = "document"  # one record found
        self.assertEqual({v["level"] for v in kinship(f).values()}, {"document"})

    def test_a_proven_wife_is_not_a_proven_mother(self):
        f = family(child("me", "grandpa", level="likely", **OPEN), child("me", "wife", level="question", **OPEN),
                   {"couple": ["grandpa", "wife"], "level": "document", "docs": ["d"]}, child("son", "grandpa", "wife"))
        k = kinship(f)
        self.assertEqual((k["grandpa"]["level"], k["wife"]["level"], k["son"]["level"]), ("likely", "question", "likely"))

    def test_in_laws_are_reached_through_marriage(self):
        k = kinship(family(child("me", "dad"), {"couple": ["me", "spouse"], "level": "family"}, child("spouse", "inlaw")))
        self.assertEqual(k["inlaw"]["level"], "family")

    def test_weakest_link_is_named_first(self):
        k = kinship(family(child("me", "a", level="likely", **OPEN), child("a", "b", level="question", **OPEN)))
        self.assertEqual(k["b"], {"level": "question", "via": [1, 0]})


class Check(unittest.TestCase):
    docs = {"d": {"title": "t", "code": "c"}}

    def errors(self, *links, **k):
        return check(family(*links, docs=k.pop("docs", self.docs), **k), ROOT)[0]

    def test_good_family_and_rival_candidates_pass(self):
        self.assertEqual(self.errors(child("me", "a", "b", level="question", **OPEN), child("me", "c", level="question", **OPEN)), [])

    def test_mistakes_are_found(self):
        for text, links, more in [
            ("more than two parents", [child("me", "a", "b"), child("me", "c", level="likely", **OPEN)], {}),
            ("what would settle it", [child("me", "a", level="likely", missing="x")], {}),
            ("no document is attached", [child("me", "a", docs=[])], {}),
            ("own ancestor", [child("me", "a"), child("a", "me")], {}),
            ("written 2 times", [child("me", "a"), child("me", "a", level="family")], {}),
            ("a.parents: unknown field", [child("me", "a")], {"a": {"parents": ["b"]}}),
            ("goes in a circle", [child("me", "a")], {"docs": {"d": {"title": "1", "code": "1", "copy_of": "e"}, "e": {"title": "2", "code": "2", "copy_of": "d"}}}),
            ("is not one of", [child("me", "a", level="sure")], {}),
        ]:
            with self.subTest(text):
                self.assertTrue(any(text in e for e in self.errors(*links, **more)))

    def test_copies_are_one_record(self):
        docs = {"a": {}, "b": {"copy_of": "a"}, "c": {"copy_of": "b"}, "z": {}}
        self.assertEqual(independent(["a", "b", "c"], docs), 1)
        self.assertEqual(independent(["b", "z"], docs), 2)


class Page(unittest.TestCase):
    def test_events(self):
        def said(event):
            d = {"title": "t", "language": "en", "me": "a", "people": {"a": {"name": "A", "living": True, "born": "1990"}, "b": {"name": "B", "died": "1950", "born": "1900"}}, "links": [], "docs": {}, "questions": [], "events": [event]}
            return " ".join(check(d, ROOT)[0])
        good = {"type": "marriage", "people": ["b"], "when": "1925", "told_by": "A"}
        self.assertEqual(said(good), "")
        self.assertIn("how it is known", said({k: v for k, v in good.items() if k != "told_by"}))
        self.assertIn("weather: source is missing", said({**good, "weather": {"text": "Snow"}}))
        self.assertIn("nobody is called ghost", said({**good, "present": [{"id": "ghost"}]}))
        self.assertIn("needs a title", said({**good, "type": "other"}))

    def test_a_record_must_be_saved_completely(self):
        d = load(ROOT / "demo/family.json")
        for key in ("transcript", "translation", "image"):
            d["docs"]["birth1908"].pop(key)
        warned = " ".join(check(d, ROOT / "demo")[1])
        for words in ("a screenshot", "the full transcript", "a translation (uk)"):
            self.assertIn(words, warned)

    def test_hidden_events(self):
        d = load(ROOT / "demo/family.json")
        hide_living(d)
        left = json.dumps(d["events"], ensure_ascii=False)
        for name in ("Oleh", "Iryna Verba", "Anna Barvinok", "accordion", "Lviv"):
            self.assertNotIn(name, left)
        self.assertIn("Karpo Sokyrko", left)

    def test_same_person_twice(self):
        twins = lambda **k: check(family(child("me", "dad", level="family"), child("a", "dad", level="family"), child("b", "dad", level="family"), a={"name": "Fedir Klen", "born": "about 1807", **k}, b={"name": "Fedir Klen", "born": "about 1809"}), ROOT)[1]
        self.assertTrue(any("written twice" in w for w in twins()))
        self.assertFalse(any("written twice" in w for w in twins(not_same=["b"])))

    def test_story_needs_a_source(self):
        f = family(child("me", "a", level="family"))
        f["stories"] = [{"title": "T", "people": ["a"], "text": ["x"]}]
        self.assertTrue(any("told_by" in b for b in check(f, ROOT)[0]))
        f["stories"][0]["told_by"] = "Aunt"
        self.assertEqual(check(f, ROOT)[0], [])

    def test_map_and_pictures_need_a_source_and_a_place(self):
        f = family(child("me", "dad"), docs={"d": {"title": "d", "code": "c"}})
        f["map"] = {"places": [{"name": "Village", "at": [49, 26], "people": ["nobody"], "docs": ["lost"]}],
                    "sheet": {"title": "Old map", "image": "none.jpg", "source": {"title": "s", "url": "x"}, "pins": {"Elsewhere": [1, 2]}}}
        f["period"] = [{"title": "Plough", "image": "none.jpg", "when": "1924", "credit": "c", "place": "Nowhere", "source": {"title": "s", "url": "https://x"}}]
        said = "\n".join(check(f, ROOT)[0])
        for part in ("nobody is called nobody", "document lost", "pin for Elsewhere", "image none.jpg not found", "Old map: the source needs a link", "Nowhere is not among"):
            self.assertIn(part, said)

    def test_people_without_dates_are_hidden_unless_they_lived_long_ago(self):
        f = family(child("me", "mum"), child("lost", "lost_mum"), child("old", "older"), old={"born": "1850"}, lost={"died": "1998"})
        f["events"], f["lines"] = [], {"mum": "Mum's family"}
        for i in ("me", "mum", "lost_mum", "older"):
            f["people"][i].pop("died")
        hide_living(f)
        self.assertEqual(set(f["people"]), {"living-1", "living-2", "living-3", "lost", "old", "older"})
        self.assertNotIn("mum", json.dumps(f).lower())
        self.assertTrue(maybe_living({"born": "1990s"}))

    def test_hidden_people_leave_the_map(self):
        f = family(child("me", "dad"), docs={"d": {"title": "d", "code": "c"}}, me={"died": None, "living": True, "born": "1990"})
        f["map"] = {"places": [{"name": "Village", "at": [49, 26], "people": ["me", "dad"]}]}
        for k in ("events", "siblings", "stories", "photos", "history", "period"):
            f.setdefault(k, [])
        hide_living(f)
        self.assertEqual(f["map"]["places"][0]["people"], ["dad"])

    def test_a_fact_needs_a_link(self):
        f = family(child("me", "dad"), docs={"d": {"title": "d", "code": "c"}})
        f["facts"] = [{"title": "Old village", "text": "t", "source": {"title": "a book", "url": "a book"}}]
        self.assertTrue(any("fact Old village" in x for x in str(check(f, ROOT)).split("\n")))
        f["facts"][0]["source"]["url"] = "https://example.org"
        self.assertNotIn("fact Old village", str(check(f, ROOT)))

    def test_outline_drops_points_but_keeps_the_shape(self):
        from outline import outline
        ring = [[x / 10, 0] for x in range(101)] + [[10, 10], [5, 9], [2, 12], [0, 10], [0, 0]]
        land = {"features": [{"properties": {"ADMIN": "Here"}, "geometry": {"type": "Polygon", "coordinates": [ring]}}]}
        river = {"features": [{"geometry": {"type": "LineString", "coordinates": [[-5, 5], [1, 5], [4, 6], [6, 5], [20, 5]]}}]}
        o = outline(land, river, "Here")
        self.assertLess(len(o["land"][0]), 10)
        self.assertIn([2, 12], o["land"][0])
        self.assertEqual(o["water"], [[[1, 5], [4, 6], [6, 5]]])

    def test_demo_is_valid(self):
        self.assertEqual(check(load(ROOT / "demo/family.json"), ROOT / "demo"), ([], []))

    def test_hidden_living_people_leave_no_trace(self):
        f = family(child("me", "olenka", level="question", why="SECRET", **OPEN), child("olenka", "old", level="family"),
                   me={"name": "Private One", "died": None, "born": "1990"}, olenka={"name": "Private Two", "died": None, "born": "1960", "note": "SECRET"})
        with tempfile.TemporaryDirectory() as t:
            Path(t, "f.json").write_text(json.dumps(f), encoding="utf-8")
            subprocess.run([sys.executable, SCRIPTS / "build_tree.py", f"{t}/f.json", f"{t}/t.html", "--hide-living"], check=True, capture_output=True)
            page = Path(t, "t.html").read_text(encoding="utf-8")
        for word in ("Private", "SECRET", "olenka", "1990", "1960"):
            self.assertNotIn(word, page)


if __name__ == "__main__":
    unittest.main()
