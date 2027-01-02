"""Create the private my-family/ folder. Existing files are never overwritten.

    python3 SKILL/scripts/new_project.py [--language uk] [--title "The Barvinok family"] [--translate uk en]

--language   the words on the tree page: en or uk
--translate  the languages every record is translated into. Ukrainian, plus the language of the page, unless you say otherwise
"""
import argparse
import json
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--language", default="en")
ap.add_argument("--translate", nargs="+")
ap.add_argument("--title", default="Our family")
a = ap.parse_args()
root = Path(__file__).resolve().parent.parent
if Path.cwd().resolve() in (root, *root.rglob("*")):
    raise SystemExit("Run this from your own folder, not from inside the skill.")
home = Path.cwd() / "my-family"
for name in ("inbox", "scans", "proofs", "photos", "letters", "people"):
    (home / name).mkdir(parents=True, exist_ok=True)


def write(path, text):
    if path.exists():
        print("kept   ", path.relative_to(home.parent))
    else:
        path.write_text(text, encoding="utf-8")
        print("created", path.relative_to(home.parent))


write(home / "family.json", json.dumps({
    "title": a.title, "me": "p1", "language": a.language, "translate": a.translate or list(dict.fromkeys(["uk", a.language])),
    "people": {"p1": {"name": "Your name", "living": True}}, "links": [],
    "events": [], "docs": {}, "questions": []}, ensure_ascii=False, indent=2) + "\n")
write(home / "search-log.csv", (root / "assets/search-log.csv").read_text(encoding="utf-8"))
write(home / "decisions.md", "# Decisions\n\nWhat the family settled, with the date.\n")
write(Path.cwd() / "AGENTS.md", "# Family history research\n\nUse the `family-history` skill for everything in this folder.\n\n"
      "`my-family/` is private. Never commit it, never upload it, never copy a name from it into another file.\n")
write(Path.cwd() / "CLAUDE.md", "@AGENTS.md\n")
ignore = Path.cwd() / ".gitignore"
lines = ignore.read_text(encoding="utf-8").splitlines() if ignore.exists() else []
new = [x for x in ("my-family/", ".venv/") if x not in lines]
if new:
    ignore.write_text("\n".join(lines + new) + "\n", encoding="utf-8")
    print(", ".join(new), "added to .gitignore")
