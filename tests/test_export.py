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
