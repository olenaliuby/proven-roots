"""Cut the same column out of many pages and stack the pieces on one image.

    python3 SKILL/scripts/margin_strips.py my-family/scans/CODE strips.jpg 147-158

The defaults suit a two-page scan with surnames written sideways along the left edge.
For another layout give the column as fractions of the page, for example the parents' column:

    ... --left 0.50 --right 0.72 --rotate 0
"""
import argparse

from PIL import Image, ImageDraw, ImageFont

from pages import frames

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("folder")
ap.add_argument("output")
ap.add_argument("pages", nargs="?")
ap.add_argument("--left", type=float, default=0.045)
ap.add_argument("--right", type=float, default=0.10)
ap.add_argument("--top", type=float, default=0.12)
ap.add_argument("--bottom", type=float, default=0.97)
ap.add_argument("--rotate", type=int, default=90, choices=[0, 90, 180, 270], help="counter-clockwise degrees")
ap.add_argument("--width", type=int, default=1800)
a = ap.parse_args()
if not 0 <= a.left < a.right <= 1 or not 0 <= a.top < a.bottom <= 1:
    raise SystemExit("left/right and top/bottom must be fractions from 0 to 1, in order")

font = ImageFont.load_default(size=26)
strips = []
for number, path in frames(a.folder, a.pages):
    page = Image.open(path).convert("RGB")
    w, h = page.size
    strip = page.crop((int(w * a.left), int(h * a.top), int(w * a.right), int(h * a.bottom)))
    if a.rotate:
        strip = strip.rotate(a.rotate, expand=True)
    strips.append((number, strip.resize((a.width, round(strip.height * a.width / strip.width)))))

sheet = Image.new("RGB", (a.width + 70, sum(s.height + 4 for _, s in strips)), "#1a1a1a")
draw = ImageDraw.Draw(sheet)
y = 0
for number, strip in strips:
    sheet.paste(strip, (70, y))
    draw.text((6, y + 10), str(number), fill="#fabe2c", font=font)
    y += strip.height + 4
sheet.save(a.output, quality=84)
print(f"{len(strips)} pages on {a.output}, {sheet.width}x{sheet.height}")
if sheet.height > 3500:
    print("This is tall. Use fewer pages per image, or small writing will be lost when it is viewed.")
