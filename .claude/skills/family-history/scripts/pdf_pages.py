"""Save the scanned pages of an archive PDF as numbered JPEG files.

    python3 SKILL/scripts/pdf_pages.py book.pdf my-family/scans/CODE/ [--width 2400]

Fast path: archive PDFs usually hold one JPEG per page, which is copied out directly.
If that fails, install pypdf (pip install pypdf) and run with --pypdf.
"""
import argparse
import io
import re
from pathlib import Path

from PIL import Image

Image.MAX_IMAGE_PIXELS = 400_000_000


def embedded_jpegs(data):
    for match in re.finditer(rb"<<(?:(?!endobj).)*?/DCTDecode(?:(?!endobj).)*?stream\r?\n", data, re.S):
        length = re.search(rb"/Length (\d+)(?! \d+ R)", match.group())
        end = match.end() + int(length.group(1)) if length else data.find(b"endstream", match.end())
        yield data[match.end():end]


def with_pypdf(path):
    from pypdf import PdfReader
    for page in PdfReader(path).pages:
        images = sorted(page.images, key=lambda i: len(i.data), reverse=True)
        if images:
            yield images[0].data


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("folder")
    ap.add_argument("--width", type=int, default=2400, help="longest side in pixels")
    ap.add_argument("--pypdf", action="store_true")
    a = ap.parse_args()
    out = Path(a.folder)
    out.mkdir(parents=True, exist_ok=True)
    source = with_pypdf(a.pdf) if a.pypdf else embedded_jpegs(Path(a.pdf).read_bytes())
    count = skipped = 0
    for raw in source:
        try:
            image = Image.open(io.BytesIO(raw))
            if image.width * image.height < 500_000:
                continue
            image = image.convert("RGB")
        except Exception:
            skipped += 1
            continue
        image.thumbnail((a.width, a.width))
        count += 1
        image.save(out / f"{count:04d}.jpg", quality=82)
    print(f"{count} pages saved to {out}" + (f", {skipped} could not be read" if skipped else ""))
    if not count:
        raise SystemExit("No pages found. Try --pypdf.")
    print("Compare this number with the page count of the PDF before relying on it.")


if __name__ == "__main__":
    main()
