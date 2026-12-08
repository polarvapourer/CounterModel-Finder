# @Author: Ibrahim Bashir
# @Date: 8 December 2026
# @Version: 1.0.0
# This script tests with invented examples. Run: python -m unittest -v

import unittest

from checker import find_countermodels
from formula import parse


class CheckerTests(unittest.TestCase):
    def test_affirming_the_consequent_has_countermodel(self):
        # p -> q, q therefore p is invalid: p=F, q=T breaks it.
        _, found = find_countermodels(["p -> q", "q"], "p")
        self.assertEqual(found, [{"p": False, "q": True}])

    def test_modus_ponens_has_no_countermodel(self):
        _, found = find_countermodels(["p -> q", "p"], "q")
        self.assertEqual(found, [])

    def test_precedence(self):
        # & binds tighter than |, so this is p | (q & r).
        self.assertEqual(parse("p | q & r"), ("or", ("var", "p"),
                         ("and", ("var", "q"), ("var", "r"))))

    def test_bad_character_is_reported(self):
        with self.assertRaises(ValueError):
            parse("p $ q")

    def test_unclosed_bracket_is_reported(self):
        with self.assertRaises(ValueError):
            parse("(p & q")


if __name__ == "__main__":
    unittest.main()