"""Draw the outline of a country for the map on the Places page.

    python3 SKILL/scripts/outline.py Ukraine      writes assets/outlines/ukraine.json, then set "outline": "ukraine"

Shapes: Natural Earth, public domain. They are downloaded once, about 14 MB, and only the simplified outline is kept.
Borders are today's, in the version that follows the point of view of the country given after --view (default: ukr).
"""
import argparse
import json
import urllib.request
from pathlib import Path

BASE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"


def lines(geometry):
    c = geometry["coordinates"]
    return {"Polygon": c, "MultiLineString": c, "LineString": [c]}.get(geometry["type"]) or [ring for part in c for ring in part]


def simpler(points, size):
    """Douglas-Peucker: drop the points that lie closer than size to the line between their neighbours."""
    if len(points) < 3:
        return points
    (ax, ay), (bx, by) = points[0], points[-1]
    length = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
    far = [abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / length if length else ((x - ax) ** 2 + (y - ay) ** 2) ** 0.5 for x, y in points]
    n = max(range(len(far)), key=far.__getitem__)
    return simpler(points[:n + 1], size)[:-1] + simpler(points[n:], size) if far[n] > size else [points[0], points[-1]]


def outline(countries, rivers, name):
    shape = [f["geometry"] for f in countries["features"] if f["properties"].get("ADMIN") == name]
    if not shape:
        raise SystemExit(f"No country is called {name}. Use the English name.")
    rings = [[p[:2] for p in r] for r in lines(shape[0])]
    xs, ys = ([p[k] for r in rings for p in r] for k in (0, 1))
    size = max(max(xs) - min(xs), max(ys) - min(ys)) / 900
    neat = lambda a: [[round(x, 3), round(y, 3)] for x, y in simpler(a, size)]
    land = [r for r in map(neat, rings) if len(r) > 5]

    def inside(x, y):
        return sum((a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0] for r in rings for a, b in zip(r, r[1:])) % 2

    water = []
    for f in rivers["features"]:
        for line in lines(f["geometry"]):
            part = []
            for p in [*line, None]:
                if p and inside(*p[:2]):
                    part.append(p[:2])
                elif part:
                    water.append(neat(part))
                    part = []
    return {"land": land, "water": [w for w in water if len(w) > 2]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("country")
    ap.add_argument("--view", default="ukr")
    a = ap.parse_args()
    get = lambda f: json.load(urllib.request.urlopen(BASE + f + ".geojson", timeout=120))
    out = Path(__file__).resolve().parent.parent / "assets" / "outlines" / (a.country.lower().replace(" ", "-") + ".json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(outline(get(f"ne_10m_admin_0_countries_{a.view}"), get("ne_10m_rivers_lake_centerlines"), a.country), separators=(",", ":")), encoding="utf-8")
    print(out, out.stat().st_size // 1024, "KB")
