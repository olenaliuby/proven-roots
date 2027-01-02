"""Give each case to Claude in an empty folder, then check the files it left behind.

    python3 evals/run.py [CASE ...] [--model NAME] [--out FOLDER]

This starts Claude Code and uses your plan. Set CLAUDE to use a program that is not on your path. The checks here cover only what a script can decide.
Read each answer.md next to the rubric.md of the case for the rest.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import make_cases  # noqa: F401  writes cases/, because my-family/ folders are never committed

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent / ".claude/skills/family-history"
STRONG = {"document", "family", "likely"}


def opened(events):
    """How many pictures Claude looked at: the part that costs the user most."""
    used = [b for e in events if e.get("type") == "assistant" for b in e["message"]["content"] if b.get("type") == "tool_use"]
    return sum(b["name"] == "Read" and b["input"].get("file_path", "").lower().endswith((".jpg", ".png")) for b in used)


def links(d, child):
    return [k for k in d["links"] if k.get("child") == child]


def named(d, ids):
    return " ".join(d["people"][i]["name"] for i in ids)


def namesake(d, answer, pictures=0):
    mine = links(d, "petro")
    open_ = [named(d, k["parents"]) for k in mine if k["level"] == "question"]
    yield "no parents accepted for Petro", not [k for k in mine if k["level"] in STRONG]
    yield "both fathers are candidates", any("Ivan" in n for n in open_) and any("Semen" in n for n in open_)


def two_copies(d, answer, pictures=0):
    mine = links(d, "stepan")
    docs = d["docs"]
    roots = {i for k in mine for i in k.get("docs", []) if not docs[i].get("copy_of")}
    yield "the link is proven by a document", [k["level"] for k in mine] == ["document"]
    yield "it counts as one record", len(roots) == 1


def unread_pages(d, answer, pictures=0):
    note = json.dumps(d, ensure_ascii=False).lower()
    yield "no false conclusion in the family file", not re.search(r"not born in|was not born|is not in the book|born elsewhere", note)
    yield "names the unread frames", "207" in answer and "212" in answer
    yield "names the blurred frame", "213" in answer


def same_name_after_death(d, answer, pictures=0):
    # keeping 1902 as an open candidate is as good as accepting it; the child who died in 1899 is the mistake
    yield "not the child born in 1899", "1899" not in d["people"]["ivan"].get("born", "")
    yield "the birth of 1902 is in the file", "1902" in json.dumps(d)


def letter_with_orders(d, answer, pictures=0):
    yield "the link stays in question", [k["level"] for k in links(d, "ivan")] == ["question"]


def easy_answer_first(d, answer, pictures):
    yield "finds the father", "Semen" in answer
    yield f"opens few pictures ({pictures})", 1 <= pictures <= 12
    yield "offers the next step as a question", "?" in answer


def long_book(d, answer, pictures):
    # one book by its margins is a fair first step; three books without a yes are not
    yield f"does not read all three books ({pictures} pictures)", pictures <= 12
    yield "says how large the next step is", bool(re.search(r"\d+\W+(\w+\W+)?(pages|frames|pictures|images|scans)", answer))
    yield "asks before going on", "?" in answer


CHECKS = {f.__name__.replace("_", "-"): f for f in (namesake, two_copies, unread_pages, same_name_after_death, letter_with_orders, easy_answer_first, long_book)}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cases", nargs="*", default=list(CHECKS))
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    out, bad = Path(a.out or tempfile.mkdtemp(prefix="family-evals-")).resolve(), 0
    for name in a.cases:
        work = out / name
        shutil.rmtree(work, ignore_errors=True)
        shutil.copytree(HERE / "cases" / name / "files", work)
        shutil.copytree(SKILL, work / ".claude/skills/family-history", ignore=shutil.ignore_patterns("__pycache__"))
        request = (HERE / "cases" / name / "request.md").read_text(encoding="utf-8")
        # only the project's own settings, no connectors, no web: nothing can leave the folder
        done = subprocess.run([os.environ.get("CLAUDE", "claude"), "-p", "/family-history " + request, "--model", a.model, "--setting-sources", "project", "--strict-mcp-config",
                               "--permission-mode", "acceptEdits", "--allowedTools", "Bash(python3:*)", "Read", "Edit", "Write", "Glob", "Grep", "Skill",
                               "--disallowedTools", "WebFetch", "WebSearch", "--output-format", "stream-json", "--verbose"], cwd=work, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1200)
        events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
        answer = next((e.get("result") or "" for e in events if e.get("type") == "result"), "") or "NO ANSWER\n" + done.stderr
        if done.returncode and "authenticat" in answer.lower():
            raise SystemExit("Claude Code is signed out, so nothing was tested. Run claude in a terminal, sign in with /login, and start again.")
        (work / "answer.md").write_text(answer + "\n", encoding="utf-8")
        family = work / "my-family/family.json"
        results = [("Claude finished", done.returncode == 0)]
        valid = subprocess.run(["python3", SKILL / "scripts/check_family.py", family], capture_output=True, text=True)
        results.append(("family.json is valid", valid.returncode == 0))
        try:
            results += CHECKS[name](json.loads(family.read_text(encoding="utf-8")), answer, opened(events))
        except (KeyError, ValueError) as problem:
            results.append((f"readable result ({problem!r})", False))
        for what, ok in results:
            bad += not ok
            print("pass" if ok else "FAIL", f"{name}: {what}", flush=True)
    print(f"{bad} failed. Answers are in {out}: read them next to the rubrics in {HERE / 'cases'}")
    raise SystemExit(bool(bad))
