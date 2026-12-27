"""Create the private my-family/ folder. Existing files are never overwritten."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
if Path.cwd().resolve() in (root, *root.rglob("*")):
    raise SystemExit("Run this from your own folder, not from inside the skill.")
home = Path.cwd() / "my-family"
for name in ("inbox", "scans", "proofs", "letters", "people"):
    (home / name).mkdir(parents=True, exist_ok=True)


def write(path, text):
    if path.exists():
        print("kept   ", path.relative_to(home.parent))
    else:
        path.write_text(text, encoding="utf-8")
        print("created", path.relative_to(home.parent))


write(home / "family.json", json.dumps({
    "title": "Our family", "me": "p1", "language": "en",
    "people": {"p1": {"name": "Your name", "level": "family", "living": True}},
    "docs": {}, "questions": []}, ensure_ascii=False, indent=2) + "\n")
write(home / "search-log.csv", (root / "assets/search-log.csv").read_text(encoding="utf-8"))
write(home / "decisions.md", "# Decisions\n\nWhat the family settled, with the date.\n")
write(Path.cwd() / "CLAUDE.md", "# Family history research\n\nUse the `family-history` skill for everything in this folder.\n\n"
      "`my-family/` is private. Never commit it, never upload it, never copy a name from it into another file.\n")
ignore = Path.cwd() / ".gitignore"
lines = ignore.read_text(encoding="utf-8").splitlines() if ignore.exists() else []
if "my-family/" not in lines:
    ignore.write_text("\n".join(lines + ["my-family/"]) + "\n", encoding="utf-8")
    print("my-family/ added to .gitignore")
