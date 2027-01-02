"""Every script, run the way a user's Claude runs it: from another folder, by path."""
import json
import re
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from test_family import ROOT, SCRIPTS

SCANS = ROOT / "demo/scans"
sys.path.insert(0, str(ROOT / "evals"))


class Tools(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def run_(self, script, *args, ok=True):
        r = subprocess.run([sys.executable, SCRIPTS / f"{script}.py", *map(str, args)], cwd=self.dir, capture_output=True, text=True)
        self.assertEqual(r.returncode == 0, ok, r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        return r.stdout + r.stderr

    def test_new_project_keeps_what_is_there(self):
        self.run_("new_project")
        log = self.dir / "my-family/search-log.csv"
        log.write_text("mine")
        (self.dir / ".gitignore").write_text("a\nmy-family/\n")
        self.run_("new_project")
        self.run_("new_project")
        self.assertEqual(log.read_text(), "mine")
        self.assertEqual((self.dir / ".gitignore").read_text(), "a\nmy-family/\n.venv/\n")

    def test_a_new_project_builds_and_its_log_reads(self):
        self.run_("new_project")
        self.run_("build_tree", "my-family/family.json", "my-family/tree.html")
        self.assertIn("0 searches", self.run_("coverage", "my-family/search-log.csv"))

    def test_a_first_tree_needs_nothing_installed(self):
        (self.dir / "off/PIL").mkdir(parents=True)
        (self.dir / "off/PIL/__init__.py").write_text("raise ImportError")
        self.run_("new_project")
        build = [sys.executable, SCRIPTS / "build_tree.py"]
        env = {**os.environ, "PYTHONPATH": str(self.dir / "off")}
        names = subprocess.run([*build, "my-family/family.json", "my-family/tree.html"], cwd=self.dir, env=env, capture_output=True, text=True)
        self.assertEqual(names.returncode, 0, names.stderr)
        pictures = subprocess.run([*build, ROOT / "demo/family.json", "t.html"], cwd=self.dir, env=env, capture_output=True, text=True)
        self.assertIn("pictures need Pillow", pictures.stderr)
        self.assertNotIn("Traceback", pictures.stderr)

    def test_the_style_guide_tells_the_real_sizes_and_colours(self):
        css = (SCRIPTS.parent / "assets/tree.css").read_text(encoding="utf-8")
        guide = (SCRIPTS.parent / "references/08-tree-page-style.md").read_text(encoding="utf-8")
        sizes = re.findall(r"\| `--(\w+)` \| (\d+) \| (\d+) \|", guide)
        colours = re.findall(r"\| `--(\w+)` \| `(#\w+)` \| `(#\w+)` \|", guide)
        self.assertEqual((len(sizes), len(colours)), (8, 7))
        for name, size, phone in sizes:
            self.assertEqual(re.search(rf"--{name}: (\d+)px", css)[1], size, name)
            self.assertIn(f"--{name}: {phone}px", css)
        light, dark = css.split(":root[data-theme=dark]")[:2]
        for name, day, night in colours:
            self.assertIn(f"--{name}: {day};", light)
            self.assertIn(f"--{name}: {night};", light if night == day else dark.split("}")[0])

    def test_agents_can_ask_the_checks_for_help(self):
        for name in ("check_family", "coverage"):
            r = subprocess.run([sys.executable, SCRIPTS / f"{name}.py", "--help"], capture_output=True, text=True)
            self.assertIn(f"{name}.py my-family/", r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_every_agent_finds_the_same_skill(self):
        self.assertEqual((ROOT / ".agents/skills/family-history/SKILL.md").read_text(encoding="utf-8"), (ROOT / ".claude/skills/family-history/SKILL.md").read_text(encoding="utf-8"))
        self.run_("new_project")
        for home in (ROOT, self.dir):
            self.assertEqual((home / "CLAUDE.md").read_text(), "@AGENTS.md\n")
            self.assertIn("my-family/` is private", (home / "AGENTS.md").read_text())

    def test_a_split_page_keeps_no_fact_in_the_html(self):
        demo = ROOT / "demo/family.json"
        (self.dir / "site").mkdir()
        self.run_("build_tree", demo, "site/index.html", "--split")
        page = (self.dir / "site/index.html").read_text(encoding="utf-8")
        data = json.loads((self.dir / "site/tree-data.json").read_text(encoding="utf-8"))
        family = json.loads(demo.read_text(encoding="utf-8"))
        for person in data["people"].values():
            self.assertNotIn(person["name"], page)
        self.assertNotIn("data:image", page + json.dumps(data))
        pictures = [x["image"] for x in [*data["docs"].values(), *data["photos"], *data["period"]] if x.get("image")]
        self.assertTrue(pictures and all((self.dir / "site" / p).exists() for p in pictures))
        family["people"][family["me"]]["born"] = "1 May 1991"  # a new fact
        for folder in ("scans", "proofs", "photos", "period"):
            if (demo.parent / folder).exists():
                (self.dir / folder).symlink_to(demo.parent / folder)
        (self.dir / "family.json").write_text(json.dumps(family), encoding="utf-8")
        self.run_("build_tree", "family.json", "site/index.html", "--split")
        self.assertEqual((self.dir / "site/index.html").read_text(encoding="utf-8"), page)
        self.assertIn("1 May 1991", (self.dir / "site/tree-data.json").read_text(encoding="utf-8"))

    def test_a_split_page_guards_the_pictures(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow is not installed")
        (self.dir / "photos").mkdir()
        (self.dir / "site").mkdir()
        Image.new("RGB", (900, 900), "red").save(self.dir / "photos/me.jpg")
        people = {"me": {"name": "Ann", "born": "1990", "living": True, "photo": "photos/me.jpg"}, "dad": {"name": "Bob", "born": "1900", "died": "1950"}}
        links = [{"child": "me", "parents": ["dad"], "level": "family", "told_by": "Ann"}]
        (self.dir / "family.json").write_text(json.dumps({"title": "t", "language": "en", "me": "me", "people": people, "links": links, "docs": {}, "questions": []}), encoding="utf-8")
        before = (self.dir / "photos/me.jpg").read_bytes()
        self.run_("build_tree", "family.json", "index.html", "--split", ok=False)  # the original is never written over
        self.assertEqual((self.dir / "photos/me.jpg").read_bytes(), before)
        self.assertNotIn("older pictures", self.run_("build_tree", "family.json", "site/index.html", "--split"))
        self.assertIn("me.jpg", self.run_("build_tree", "family.json", "site/index.html", "--split", "--hide-living"))

    def test_weather_never_guesses(self):
        self.assertIn("starts in 1940", self.run_("weather", "1896-02-09", "48.9", "28.1", ok=False))
        sys.path.insert(0, str(SCRIPTS))
        from weather import describe
        self.assertEqual(describe({"temperature_2m_min": [-17.2], "temperature_2m_max": [-8.0], "snowfall_sum": [0.0], "precipitation_sum": [0.0], "cloud_cover_mean": [5]}), "\u221217 to \u22128 \u00b0C, clear, dry")
        self.assertEqual(describe({"temperature_2m_min": [None], "temperature_2m_max": [None]}), "")

    def test_exports_carry_events_and_transcripts(self):
        demo = ROOT / "demo/family.json"
        self.run_("export", "gedcom", demo, "t.ged")
        self.run_("export", "report", demo, "t.html")
        self.run_("export", "obsidian", demo, "vault")
        ged = (self.dir / "t.ged").read_text(encoding="utf-8")
        self.assertIn("1 MARR\n2 DATE @#DJULIAN@ 28 JAN 1896", ged)
        for text in (ged, (self.dir / "t.html").read_text(encoding="utf-8"), (self.dir / "vault/Ivan Barvinok.md").read_text(encoding="utf-8")):
            for words in ("Luka Klen (witness)", "\u041f\u043e\u0440\u0443\u0447\u0438\u0442\u0435\u043b\u0438", "\u0421\u0432\u0456\u0434\u043a\u0438"):
                self.assertIn(words, text)

    def test_scans(self):
        self.run_("contact_sheet", SCANS, "sheet.jpg", "1-5")
        self.run_("margin_strips", SCANS, "strips.jpg", "1-3")
        self.assertIn("Not in the folder: 9", self.run_("contact_sheet", SCANS, "sheet.jpg", "5,9"))
        self.run_("contact_sheet", SCANS, "sheet.jpg", "90-99", ok=False)
        self.run_("margin_strips", SCANS, "strips.jpg", "1", "--left", "0.9", "--right", "0.1", ok=False)

    def test_proof(self):
        page = SCANS / "0001.jpg"
        self.run_("crop_proof", page, "p/proof.jpg", 10, 10, 400, 200, "--label", "f. 000, \u0441\u043f\u0440. 1")
        with Image.open(self.dir / "p/proof.jpg") as proof:
            self.assertEqual(proof.width, 400)
        self.run_("crop_proof", page, "x.jpg", 10, 10, 90000, 200, "--label", "x", ok=False)

    def test_pdf(self):
        pages = [Image.open(SCANS / f"000{n}.jpg").convert("RGB") for n in (1, 2, 3)]
        pages[0].save(self.dir / "book.pdf", save_all=True, append_images=pages[1:])
        self.assertIn("3 pages", self.run_("pdf_pages", "book.pdf", "out"))
        self.assertEqual(len(list((self.dir / "out").glob("*.jpg"))), 3)

    def test_page_hides_the_living(self):
        demo = ROOT / "demo/family.json"
        self.run_("build_tree", demo, "t.html", "--hide-living")
        text = (self.dir / "t.html").read_text(encoding="utf-8")
        for i, p in json.loads(demo.read_text(encoding="utf-8"))["people"].items():
            if p.get("living"):
                self.assertNotRegex(text, rf"\b{re.escape(p['name'])}\b")

    def test_a_broken_family_file_is_refused(self):
        (self.dir / "f.json").write_text(json.dumps({"me": "a", "people": {"a": {"name": "A"}}, "links": [{"child": "a", "parents": ["ghost"], "level": "document"}]}))
        for args in (("build_tree", "f.json", "t.html"), ("export", "gedcom", "f.json", "t.ged")):
            self.assertIn("Fix family.json first", self.run_(*args, ok=False))


class Repository(unittest.TestCase):
    def test_links_between_documents_work(self):
        for page in [p for p in ROOT.rglob("*.md") if not {".git", "my-family"} & set(p.parts)]:
            for target in re.findall(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", page.read_text(encoding="utf-8")):
                if "..." not in target and page.parts[-2] != "cases":
                    self.assertTrue((page.parent / target).exists(), f"{page.relative_to(ROOT)} -> {target}")

    def test_the_skill_names_only_scripts_that_exist(self):
        text = " ".join(p.read_text(encoding="utf-8") for p in SCRIPTS.parent.rglob("*.md"))
        for name in set(re.findall(r"SKILL/scripts/(\w+\.py)", text)):
            self.assertTrue((SCRIPTS / name).exists(), name)

    def test_case_files_match_their_source(self):
        import make_cases
        from run import CHECKS
        made = {p.name for p in make_cases.HERE.iterdir()}
        self.assertEqual(made, set(CHECKS))


if __name__ == "__main__":
    unittest.main()
