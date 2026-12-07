import unittest

from text_utils import normalize_whitespace


class NormalizeWhitespaceTests(unittest.TestCase):
    def test_multiple_consecutive_spaces(self):
        self.assertEqual(normalize_whitespace("  a   b  "), "a b")

    def test_tabs(self):
        self.assertEqual(normalize_whitespace("a\tb"), "a b")

    def test_newlines(self):
        self.assertEqual(normalize_whitespace("a\n\nb"), "a b")

    def test_empty_string(self):
        self.assertEqual(normalize_whitespace(""), "")

    def test_all_whitespace(self):
        self.assertEqual(normalize_whitespace("   \t\n  "), "")

    def test_mixed_whitespace(self):
        self.assertEqual(normalize_whitespace(" a\t\n b  c "), "a b c")


if __name__ == "__main__":
    unittest.main()
