"""Shared helpers for the scan tools."""
import re
from pathlib import Path


def frames(folder, spec=None):
    """Return [(number, path)] for page images in a folder, for example spec '1-40,55'."""
    found = {}
    for path in Path(folder).iterdir():
        if path.suffix.lower() in {".jpg", ".jpeg", ".png", ".tif", ".tiff"}:
            match = re.search(r"(\d+)(?!.*\d)", path.stem)
            if match:
                found[int(match.group(1))] = path
    if not found:
        raise SystemExit(f"No page images in {folder}")
    if not spec:
        wanted = sorted(found)
    else:
        wanted = []
        for part in spec.split(","):
            first, _, last = part.partition("-")
            wanted += range(int(first), int(last or first) + 1)
    missing = [n for n in wanted if n not in found]
    if missing:
        print("Not in the folder:", ", ".join(map(str, missing)))
    pages = [(n, found[n]) for n in wanted if n in found]
    if not pages:
        raise SystemExit("None of the requested pages are in the folder")
    return pages
