"""What was the weather on that day? Ask the Open-Meteo archive, which starts in 1940.

    python3 SKILL/scripts/weather.py 1955-10-16 48.9 28.1

Give the date by today's calendar and rough coordinates. Only the date and the coordinates, rounded to about 10 km, are sent.
The answer is a modelled value for the area, not a reading at the church door, and the source line says so.
Before 1940 use a source of the time: a station journal, a newspaper, a diary, or what a relative remembers.
"""
import json
import sys
import urllib.request
from datetime import date

SKY = ((25, "clear"), (60, "partly cloudy"), (101, "overcast"))


def describe(d):
    """The day in words, from the values of one day. A missing value is left out, never guessed."""
    low, high, water, snow, cloud = (d.get(k, [None])[0] for k in ("temperature_2m_min", "temperature_2m_max", "precipitation_sum", "snowfall_sum", "cloud_cover_mean"))
    parts = []
    if low is not None and high is not None:
        parts.append(f"{low:.0f} to {high:.0f} °C".replace("-", "\u2212"))
    if cloud is not None:
        parts.append(next(word for limit, word in SKY if cloud < limit))
    if snow:
        parts.append(f"{snow:.0f} cm of snow" if snow >= 1 else "a little snow")
    if water is not None and not snow:
        parts.append(f"{water:.0f} mm of rain" if water >= 1 else "a little rain" if water else "dry")
    return ", ".join(parts)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    try:
        day, lat, lon = date.fromisoformat(sys.argv[1]), round(float(sys.argv[2]), 1), round(float(sys.argv[3]), 1)
    except ValueError as problem:
        raise SystemExit(f"{problem}. Write the date as 1955-10-16 and the coordinates as 48.9 28.1")
    if day.year < 1940:
        raise SystemExit("This archive starts in 1940. For an earlier day look for a source of the time, or leave the weather out.")
    url = (f"https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}&start_date={day}&end_date={day}"
           "&daily=temperature_2m_min,temperature_2m_max,precipitation_sum,snowfall_sum,cloud_cover_mean&timezone=auto")
    try:
        with urllib.request.urlopen(url, timeout=30) as reply:
            text = describe(json.load(reply)["daily"])
    except (OSError, KeyError, ValueError) as problem:
        raise SystemExit(f"No answer from the weather archive: {problem}")
    if not text:
        raise SystemExit("The archive has no values for that day.")
    print(json.dumps({"weather": {"text": text, "source": "Open-Meteo historical weather, ERA5 reanalysis: a modelled value for the area, not a local reading"}}, ensure_ascii=False, indent=2))
