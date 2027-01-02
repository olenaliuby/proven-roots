import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_family import SCRIPTS

from export import ged_date
from family import load

DEMO = SCRIPTS.parents[3] / "demo/family.json"


def run(script, *args):
    return subprocess.run([sys.executable, SCRIPTS / script, *map(str, args)], check=True, capture_output=True, text=True).stdout


class Export(unittest.TestCase):
    def setUp(self):
        self.dir = Path(self.enterContext(tempfile.TemporaryDirectory())) if hasattr(self, "enterContext") else Path(tempfile.mkdtemp())

    def test_dates(self):
        for ours, theirs in {"1905": "1905", "about 1905": "ABT 1905", "14 March 1930": "14 MAR 1930", "1930-03-14": "14 MAR 1930",
                             "14.03.1930": "14 MAR 1930", "before 1943": "BEF 1943", "1903-1906": "BET 1903 AND 1906",
                             "spring 1911": "(spring 1911)", "14 Brumaire 1930": "(14 Brumaire 1930)", "\u0431\u043b\u0438\u0437\u044c\u043a\u043e 1880": "ABT 1880"}.items():
            self.assertEqual(ged_date(ours), theirs)

    def test_import_keeps_everything_or_says_so(self):
        """dates, places, weddings, work and married names come over; the rest is named"""
        (self.dir / "a.ged").write_text("""0 HEAD
0 @I1@ INDI
1 NAME Anna /Test/
2 _MARNM Sample
1 BIRT
2 DATE 29 AUG 1996
2 PLAC Hometown
1 OCCU Baker
1 EMAIL a@example.org
0 @I2@ INDI
1 NAME Ben /Sample/
0 @F1@ FAM
1 HUSB @I2@
1 WIFE @I1@
1 MARR
2 DATE 21 MAY 2021
2 PLAC Big City
0 TRLR
""", encoding="utf-8")
        said = run("gedcom_to_family.py", self.dir / "a.ged", self.dir / "a.json", "--me", "Anna Test")
        d = json.loads((self.dir / "a.json").read_text(encoding="utf-8")); p = d["people"]["I1"]
        self.assertEqual((p["born"], p["born_at"]), ("29 AUG 1996", "Hometown"))
        self.assertEqual(p["facts"], [["Married name", "Sample"], ["Work", "Baker"]])
        self.assertEqual((d["events"][0]["when"], d["events"][0]["place"]), ("21 MAY 2021", "Big City"))
        self.assertIn("EMAIL (1)", getattr(said, "stdout", said) or "")

    def test_research_never_replaces_the_source_silently(self):
        ged = ("0 HEAD\n1 CHAR UTF-8\n0 @X01@ INDI\n1 NAME Anna /Test/\n1 BIRT\n2 DATE 1 MAY 1990\n0 @X02@ INDI\n1 NAME Petro /Test/\n1 DEAT Y\n"
               "1 NOTE He kept b").encode() + "ї".encode()[:1] + b"\n2 CONC " + "ї".encode()[1:] + "\n0 @F1@ FAM\n1 HUSB @X02@\n1 CHIL @X01@\n0 TRLR\n".encode()
        (self.dir / "s.ged").write_bytes(ged)
        run("gedcom_to_family.py", self.dir / "s.ged", self.dir / "g.json", "--me", "1", "--short-ids", "--language", "uk")
        base = json.loads((self.dir / "g.json").read_text(encoding="utf-8"))
        self.assertEqual(base["people"]["1"]["born"], "01.05.1990")
        self.assertIn("bї", base["people"]["2"]["source_notes"][0])  # a letter cut in two is whole again
        research = {"people": {"2": {"name": "Peter Test"}}}
        from merge_research import merge
        out, wrong, unread = merge(base, research)
        self.assertTrue(wrong and unread == ["2"])
        research["people"]["2"]["was"] = {"name": "Petro Test"}
        research["notes_read"] = ["2"]
        out, wrong, unread = merge(base, research)
        self.assertEqual((wrong, unread, out["people"]["2"]["name"], out["people"]["2"]["died"]), ([], [], "Peter Test", "unknown"))

    def test_schema_names_the_unknown_field(self):
        from schema import faults
        demo = json.loads(DEMO.read_text(encoding="utf-8"))
        self.assertEqual(list(faults(demo)), [])
        next(iter(demo["people"].values()))["brth"] = "1900"
        self.assertEqual(len(list(faults(demo))), 1)

    def test_consolidate_keeps_the_original_file(self):
        from consolidate import consolidate, kids, missing, read
        ged = ("0 HEAD\n1 CHAR UTF-8\n0 @X01@ INDI\n1 NAME Anna /Test/\n2 GIVN Anna\n1 _UID AA\n1 FAMC @F1@\n1 OBJE\n2 FILE https://example.org/expires.jpg\n2 _PHOTO_RIN MH:P5\n"
               "0 @X02@ INDI\n1 NAME Petro /Test/\n1 NOTE line one\n2 CONT line two\n1 FAMS @F1@\n0 @X03@ INDI\n1 NAME //\n1 FAMS @F1@\n0 @X04@ INDI\n1 NAME Anna /Test/\n1 FAMC @F1@\n"
               "0 @F1@ FAM\n1 HUSB @X02@\n1 WIFE @X03@\n1 CHIL @X01@\n1 CHIL @X04@\n0 TRLR\n")
        src, out = self.dir / "s.ged", self.dir / "export/t.ged"
        src.write_text(ged, encoding="utf-8")
        (self.dir / "saved").mkdir()
        (self.dir / "saved/P5.jpg").write_bytes(b"photo")
        data = {"title": "T", "language": "en", "start": "1", "docs": {}, "events": [], "links": [{"child": "1", "parents": ["2", "n1"], "level": "family"}, {"couple": ["2", "n1"], "level": "family"}],
                "people": {"1": {"name": "Hanna Test", "born": "1900"}, "2": {"name": "Petro Test", "note": "New " + "word " * 90}, "n1": {"name": "Olha Found", "sex": "F"}}}
        said = consolidate(src, data, out, photos=self.dir / "saved", same=[("4", "1")])
        after = {r["ref"]: r for r in read(out) if r["ref"]}
        self.assertEqual(src.read_text(encoding="utf-8"), ged)
        self.assertEqual([k["v"] for k in kids(after["@X01@"], "NAME")], ["Hanna /Test/", "Anna /Test/"])
        self.assertEqual(kids(kids(after["@X01@"], "OBJE")[0], "FILE")[0]["v"], "photos/P5.jpg")
        self.assertTrue((self.dir / "export/photos/P5.jpg").is_file())
        self.assertIn("New " + ("word " * 90).strip(), [k["v"].strip() for k in kids(after["@X02@"], "NOTE")])
        self.assertIn("line one\nline two", [k["v"] for k in kids(after["@X02@"], "NOTE")])
        self.assertIn("@X03@", after)  # nameless, and still in the file
        self.assertNotIn("@X04@", after)
        self.assertTrue(any("second copy" in x for x in said))
        self.assertEqual({r for r, _, _ in missing(src, out)} - {"@X04@"}, {"@F1@", "@X03@"})  # the twin, and the nameless wife whose place in the family Olha takes

    def test_reasons_and_questions_reach_the_gedcom(self):
        from export import gedcom
        data = {"title": "T", "language": "en", "docs": {}, "events": [], "people": {"1": {"name": "Hanna Test"}, "2": {"name": "Petro Test"}},
                "links": [{"child": "1", "parents": ["2"], "level": "likely", "fits": ["The village is the same."], "against": ["The surname differs."], "settle": ["The birth record."]}],
                "questions": [{"title": "Is this our Petro?", "people": ["2"], "fits": ["The age fits."]}],
                "history": [{"when": "1914", "title": "The war", "source": {"title": "S", "url": "https://example.org"}, "lives": [{"people": ["2"], "text": "He came back.", "told_by": "Hanna", "level": "question"}]}]}
        gedcom(data, self.dir / "r.ged")
        text = (self.dir / "r.ged").read_text(encoding="utf-8")
        for part in ("The village is the same.", "The surname differs.", "The birth record.", "Open question: Is this our Petro?", "The age fits.", "1914, The war: He came back.", "In question, not a fact."):
            self.assertIn(part, text)

    def test_inlaws_leave_the_page_but_not_the_family(self):
        from family import without_inlaws
        kid = lambda c, *p: {"child": c, "parents": list(p), "level": "family"}
        names = "me mum gran uncle aunt aunts_dad aunts_sister aunts_son cousin love loves_mum baby"
        data = {"me": "me", "people": {n: {"name": n} for n in names.split()}, "docs": {"d": {}}, "questions": [], "stories": [], "photos": [],
                "events": [{"type": "other", "people": ["aunt", "aunts_dad"], "present": [{"id": "aunts_sister", "role": "witness"}]}, {"type": "other", "people": ["aunts_dad"]}],
                "siblings": [{"people": ["aunt", "aunts_sister"]}],
                "links": [kid("me", "mum"), kid("mum", "gran"), kid("uncle", "gran"), kid("cousin", "uncle", "aunt"), kid("aunt", "aunts_dad"),
                          kid("aunts_son", "aunt"), {"couple": ["me", "love"], "level": "family"}, kid("love", "loves_mum"), kid("baby", "me", "love")]}
        self.assertEqual(without_inlaws(data), ["aunts_dad", "aunts_sister", "loves_mum"])
        self.assertEqual(data["events"][0]["present"], [{"role": "witness", "name": "aunts_sister"}])
        self.assertEqual([e["people"] for e in data["events"]], [["aunt"]])
        self.assertEqual((len(data["links"]), data["siblings"]), (7, []))

    def test_the_count_before_the_search_comes_from_the_file(self):
        from family import before
        base = {"me": "a", "people": {"a": {"name": "A", "born": "1990"}, "b": {"name": "?"}, "c": {"name": "C", "born": "1930"}, "d": {"name": "D"}, "e": {"name": "E"}},
                "links": [{"child": "a", "parents": ["b", "d"], "level": "family"}, {"child": "b", "parents": ["c"], "level": "family"}, {"child": "d", "parents": ["e"], "level": "family"}]}
        self.assertEqual(before(base, {"e"}, "x"), {"date": "x", "people": 3, "dated": 2, "parents": 0, "weddings": 0, "ancestors": 2, "back": 2, "earliest": 1930})
        self.assertEqual(len(base["people"]), 5)

    def test_gedcom_there_and_back(self):
        run("export.py", "gedcom", DEMO, self.dir / "t.ged")
        run("gedcom_to_family.py", self.dir / "t.ged", self.dir / "back.json", "--me", "Anna Barvinok")
        old, new = load(DEMO), load(self.dir / "back.json")

        def shape(d):
            """Accepted parents and people by name and birth, so that two namesakes stay apart."""
            who = lambda i: (d["people"][i]["name"], re.sub(r"\D", "", d["people"][i].get("born", "")), d["people"][i].get("place"))
            return sorted(map(str, map(who, d["people"]))), {(who(k["child"]), who(p)) for k in d["links"] if "child" in k and k["level"] != "question" for p in k["parents"]}
        self.assertEqual(shape(old), shape(new))

    def test_doubt_never_becomes_a_parent(self):
        run("export.py", "gedcom", DEMO, self.dir / "t.ged")
        text = (self.dir / "t.ged").read_text(encoding="utf-8-sig")
        rival = re.search(r"0 (@I\d+@) INDI\n1 NAME Paraskeva", text)[1]
        self.assertNotRegex(text, rf"1 (HUSB|WIFE) {rival}")
        self.assertIn("In question, not a fact", text)
        run("export.py", "gedcom", DEMO, self.dir / "p.ged", "--proven")
        self.assertLess((self.dir / "p.ged").read_text(encoding="utf-8").count("1 CHIL"), text.count("1 CHIL"))
        self.assertTrue(all(len(line) < 255 for line in text.splitlines()))

    def test_living_people_leave_no_trace(self):
        data = json.loads(DEMO.read_text(encoding="utf-8"))
        names = {p["name"] for p in data["people"].values() if p.get("living")}
        self.assertTrue(names)
        for kind, name in (("gedcom", "t.ged"), ("report", "r.html"), ("obsidian", "vault")):
            run("export.py", kind, DEMO, self.dir / name, "--hide-living")
            files = [self.dir / name] if kind != "obsidian" else list((self.dir / name).glob("*.md"))
            text = " ".join(f.read_text(encoding="utf-8") + f.name for f in files).replace("/", "")
            self.assertFalse([n for n in names if re.search(rf"\b{n}\b", text)], kind)

    def test_someone_not_linked_yet_does_not_stop_anything(self):
        data = json.loads(DEMO.read_text(encoding="utf-8"))
        data.pop("period", None)  # the pictures stay with the demo
        data["people"]["stranger"] = {"name": "Unlinked Person", "died": "unknown"}
        for doc in data["docs"].values():
            doc.pop("image", None)
        f = self.dir / "f.json"
        f.write_text(json.dumps(data), encoding="utf-8")
        run("build_tree.py", f, self.dir / "t.html")
        run("export.py", "report", f, self.dir / "r.html")
        self.assertIn("not linked yet", (self.dir / "r.html").read_text(encoding="utf-8"))
        run("export.py", "gedcom", f, self.dir / "t.ged")
        run("gedcom_to_family.py", self.dir / "t.ged", self.dir / "b.json", "--me", "Anna Barvinok")
        run("build_tree.py", self.dir / "b.json", self.dir / "b.html")

    def test_obsidian_keeps_what_the_user_wrote(self):
        vault = self.dir / "vault"
        run("export.py", "obsidian", DEMO, vault)
        note = vault / "Ivan Barvinok.md"
        note.write_text(note.read_text(encoding="utf-8") + "Grandma's story.", encoding="utf-8")
        (vault / "Maria Dub.md").write_text("My own note", encoding="utf-8")
        out = run("export.py", "obsidian", DEMO, vault)
        self.assertIn("Grandma's story.", note.read_text(encoding="utf-8"))
        self.assertEqual((vault / "Maria Dub.md").read_text(encoding="utf-8"), "My own note")
        self.assertIn("Maria Dub.md", out)
        self.assertEqual(len(list(vault.glob("Hryhorii Barvinok*.md"))), 2)


if __name__ == "__main__":
    unittest.main()
