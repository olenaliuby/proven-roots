"""Show which pages of each book are still unread, and which empty results prove nothing yet.

    python3 SKILL/scripts/coverage.py my-family/search-log.csv
"""
import csv
import re
import sys

COLUMNS = ["date", "source", "code", "place", "years", "looked_for", "section", "pages_read", "unreadable", "result", "link", "note"]
RESULTS = {"found", "none", "not online", "blocked", "error"}


def pages(text):
    """'147-150, 152' -> {147, 148, 149, 150, 152}"""
    found = set()
    for part in filter(None, re.split(r"[,;\s]+", re.sub(r"\s*[-\u2013\u2014]\s*", "-", (text or "").strip()))):
        m = re.fullmatch(r"(\d+)(?:-(\d+))?", part)
        if not m or int(m[2] or m[1]) < int(m[1]):
            raise ValueError(f"cannot read the page range {part!r}")
        found |= set(range(int(m[1]), int(m[2] or m[1]) + 1))
    return found


def spans(numbers):
    out = []
    for n in sorted(numbers):
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ",".join(str(a) if a == b else f"{a}-{b}" for a, b in out)


def summary(rows):
    """One result for each book and each name, with all attempts added up."""
    books, bad = {}, []
    for number, row in enumerate(rows, 2):
        row = {k: (v or "").strip() for k, v in row.items() if k}
        code = re.sub(r"\s+", " ", row.get("code") or row.get("source") or "?")
        if row.get("result") not in RESULTS:
            bad.append(f"line {number}: result is {row.get('result')!r}, use one of {', '.join(sorted(RESULTS))}")
        try:
            section, read, dim = (pages(row.get(k)) for k in ("section", "pages_read", "unreadable"))
        except ValueError as problem:
            bad.append(f"line {number}: {problem}")
            continue
        book = books.setdefault((code.lower(), row.get("looked_for", "").lower()), {
            "code": code, "looked_for": row.get("looked_for") or "?", "section": set(), "read": set(), "dim": set(), "results": [], "twice": set()})
        book["twice"] |= book["read"] & (read - dim)
        book["section"] |= section
        book["read"] |= read - dim
        book["dim"] |= dim
        book["results"].append(row.get("result"))
    for (code, name), book in books.items():
        # a complete list of everyone also answers for each name
        full = books.get((code, "everyone"))
        if full and name != "everyone":
            book["read"] |= full["read"]
        book["dim"] -= book["read"]
        book["left"] = book["section"] - book["read"] - book["dim"]
    return list(books.values()), bad


def verdict(book):
    if "found" in book["results"]:
        return "found" + (f"; still unread {spans(book['left'])}" if book["left"] else "")
    if "none" in book["results"]:
        if not book["section"]:
            return "not found, but the log does not say which pages had to be read. It proves nothing yet"
        if book["left"]:
            return f"not found yet. Still unread: {spans(book['left'])}"
        if book["dim"]:
            return f"not on the readable pages. Could not be read: {spans(book['dim'])}"
        return "not there: every page of the section was read"
    return f"not searched: {book['results'][-1] or 'no result'}"


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        raise SystemExit(__doc__)
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        lost = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
        if lost:
            raise SystemExit("The log has no column " + ", ".join(lost))
        found, errors = summary(reader)
    for line in errors:
        print("ERROR  ", line)
    for b in found:
        print(f"{b['code']} | {b['looked_for']}: {verdict(b)}")
        if b["twice"]:
            print(f"        read more than once: {spans(b['twice'])}")
    print(f"{len(found)} searches, {sum(bool(b['left']) for b in found)} unfinished, {len(errors)} lines with mistakes")
    sys.exit(bool(errors))
