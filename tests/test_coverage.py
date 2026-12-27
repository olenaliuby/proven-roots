import csv
import io
import unittest

import test_family  # noqa: F401  puts the scripts on the path
from coverage import COLUMNS, pages, spans, summary, verdict

HEAD = "code,looked_for,section,pages_read,unreadable,result\n"


def read(text):
    return summary(csv.DictReader(io.StringIO(HEAD + text)))


class Coverage(unittest.TestCase):
    def test_ranges(self):
        self.assertEqual(spans(pages("147 \u2013 150, 152;153")), "147-150,152-153")
        for wrong in ("9-3", "all", "12v"):
            with self.assertRaises(ValueError):
                pages(wrong)

    def test_attempts_add_up_and_gaps_show(self):
        books, _ = read('A,Dub,1-10,1-4,,none\nA,Dub,1-10,"6-9",,none\n')
        self.assertIn("Still unread: 5,10", verdict(books[0]))

    def test_none_counts_only_after_a_full_reading(self):
        self.assertIn("every page", verdict(read("A,Dub,1-3,1-3,,none\n")[0][0]))
        self.assertIn("proves nothing", verdict(read("A,Dub,,,,none\n")[0][0]))
        self.assertIn("Could not be read: 2", verdict(read("A,Dub,1-3,1-3,2,none\n")[0][0]))
        self.assertIn("not searched", verdict(read("A,Dub,,,,not online\n")[0][0]))

    def test_one_surname_does_not_answer_for_another(self):
        books, _ = read("A,Dub,1-3,1-3,,none\nA,Rak,1-3,1,,none\n")
        self.assertIn("2-3", verdict(books[1]))
        books, _ = read("A,everyone,1-3,1-3,,found\nA,Rak,1-3,1,,none\n")
        self.assertIn("every page", verdict(books[1]))

    def test_mistakes_and_repeats_are_reported(self):
        books, bad = read("A,Dub,1-3,1-2,,none\nA,Dub,1-3,2-3,,none\nA,Dub,x,,,maybe\n")
        self.assertEqual(books[0]["twice"], {2})
        self.assertEqual(len(bad), 2)

    def test_template_matches(self):
        head = (test_family.SCRIPTS.parent / "assets/search-log.csv").read_text().strip()
        self.assertEqual(head.split(","), COLUMNS)


if __name__ == "__main__":
    unittest.main()
