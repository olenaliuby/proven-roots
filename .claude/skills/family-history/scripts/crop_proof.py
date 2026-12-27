"""Crop one record from a page and print its archive code underneath.

    python3 SKILL/scripts/crop_proof.py page.jpg proof.jpg X Y WIDTH HEIGHT --label "code, sheet, entry"
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("page")
ap.add_argument("output")
ap.add_argument("box", nargs=4, type=int, metavar=("X", "Y", "WIDTH", "HEIGHT"))
ap.add_argument("--label", required=True)
a = ap.parse_args()

page = Image.open(a.page).convert("RGB")
x, y, w, h = a.box
if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > page.width or y + h > page.height:
    raise SystemExit(f"The box is outside the page, which is {page.width}x{page.height}")
crop = page.crop((x, y, x + w, y + h))
size = max(18, w // 60)
font = None
for name in ("Arial Unicode.ttf", "DejaVuSans.ttf", "Arial.ttf", "arial.ttf"):
    try:
        font = ImageFont.truetype(name, size)
        break
    except OSError:
        pass
font = font or ImageFont.load_default(size=size)
out = Image.new("RGB", (w, h + size * 2), "#f8f8f8")
out.paste(crop, (0, 0))
ImageDraw.Draw(out).text((size // 2, h + size // 3), a.label, fill="#1a1a1a", font=font)
Path(a.output).parent.mkdir(parents=True, exist_ok=True)
out.save(a.output, quality=88)
print(a.output, out.size)
