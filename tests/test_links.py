"""Every link to a file in this repository leads somewhere."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Links(unittest.TestCase):
    def test_files_exist(self):
        missing = []
        for page in [ROOT / "index.html", *ROOT.rglob("*.md")]:
            if "my-family" in page.parts or ".venv" in page.parts:
                continue
            text = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.S)
            for link in re.findall(r"\]\(([^)\s]+)\)|^\[[^\]]+\]: (\S+)|(?:href|src)=\"([^\"]+)\"", text, re.M):
                link = "".join(link).split("#")[0]
                if link and ":" not in link and not (page.parent / link).exists():
                    missing.append(f"{page.relative_to(ROOT)}: {link}")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
