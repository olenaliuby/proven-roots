"""Put many page thumbnails on one image, to find where a section starts.

    python3 SKILL/scripts/contact_sheet.py my-family/scans/CODE sheet.jpg 1-60 [--columns 10] [--width 200]
"""
import argparse

from PIL import Image, ImageDraw, ImageFont

from pages import frames

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("folder")
ap.add_argument("output")
ap.add_argument("pages", nargs="?")
ap.add_argument("--columns", type=int, default=10)
ap.add_argument("--width", type=int, default=200)
a = ap.parse_args()

font = ImageFont.load_default(size=20)
thumbs = []
for number, path in frames(a.folder, a.pages):
    image = Image.open(path).convert("RGB")
    thumbs.append((number, image.resize((a.width, round(image.height * a.width / image.width)))))

lines = [thumbs[i:i + a.columns] for i in range(0, len(thumbs), a.columns)]
heights = [max(t.height for _, t in line) for line in lines]
sheet = Image.new("RGB", (a.columns * a.width, sum(heights)), "white")
draw = ImageDraw.Draw(sheet)
y = 0
for line, height in zip(lines, heights):
    for column, (number, thumb) in enumerate(line):
        x = column * a.width
        sheet.paste(thumb, (x, y))
        draw.rectangle((x, y, x + 48, y + 24), fill="#fabe2c")
        draw.text((x + 4, y + 1), str(number), fill="#1a1a1a", font=font)
    y += height
sheet.save(a.output, quality=82)
print(f"{len(thumbs)} pages on {a.output}")
