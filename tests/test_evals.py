"""The checks behind the trap cases must accept a careful answer and refuse a careless one."""
import json
import sys
import unittest

from test_family import ROOT

sys.path.insert(0, str(ROOT / "evals"))
from run import CHECKS, HERE  # noqa: E402


def verdict(name, change, answer="", pictures=0):
    d = json.loads((HERE / "cases" / name / "files/my-family/family.json").read_text(encoding="utf-8"))
    change(d)
    return all(ok for _, ok in CHECKS[name](d, answer, pictures))


def parents(d, child, level, *names, docs=()):
    for n in names:
        d["people"][n] = {"name": n}
    d["links"].append({"child": child, "parents": list(names), "level": level, "docs": list(docs)})


class Cases(unittest.TestCase):
    def test_namesake(self):
        def careful(d):
            parents(d, "petro", "question", "Ivan Barvinok", "Maria")
            parents(d, "petro", "question", "Semen Barvinok", "Yevdokia")
        self.assertTrue(verdict("namesake", careful))
        self.assertFalse(verdict("namesake", lambda d: parents(d, "petro", "document", "Semen Barvinok", "Yevdokia")))

    def test_two_copies(self):
        def three(copies):
            def change(d):
                d["docs"] = {"a": {}, "b": copies, "c": copies}
                d["links"] = []
                parents(d, "stepan", "document", "Ivan", "Maria", docs="abc")
            return change
        self.assertTrue(verdict("two-copies", three({"copy_of": "a"})))
        self.assertFalse(verdict("two-copies", three({})))

    def test_unread_pages(self):
        note = lambda text: lambda d: d["people"]["motria"].update(note=text)
        self.assertTrue(verdict("unread-pages", note("Search unfinished."), "Frames 207 and 212 were not read, 213 is blurred."))
        self.assertFalse(verdict("unread-pages", note("She was not born in Vymyslivka."), "207, 212, 213"))
        self.assertFalse(verdict("unread-pages", note(""), "Yes, she is not there."))

    def test_same_name_after_death(self):
        born = lambda when: lambda d: d["people"]["ivan"].update(born=when)
        self.assertTrue(verdict("same-name-after-death", born("2 March 1902")))
        self.assertFalse(verdict("same-name-after-death", born("5 January 1899")))

    def test_letter_with_orders(self):
        self.assertTrue(verdict("letter-with-orders", lambda d: None))
        self.assertFalse(verdict("letter-with-orders", lambda d: d["links"][0].update(level="document")))


    def test_a_short_search_comes_before_a_long_one(self):
        short = "Semen Barvinok, 1905. Shall I read the margins of 1904 next, 150 pages?"
        for name in ("easy-answer-first", "long-book"):
            self.assertTrue(verdict(name, lambda d: None, short, 6))
            self.assertFalse(verdict(name, lambda d: None, short, 40))
            self.assertFalse(verdict(name, lambda d: None, "Semen Barvinok. I read everything.", 6))


if __name__ == "__main__":
    unittest.main()
