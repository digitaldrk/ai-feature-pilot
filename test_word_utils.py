import unittest

from word_utils import count_words


class TestCountWords(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_multiple_consecutive_spaces(self):
        self.assertEqual(count_words("a   b"), 2)

    def test_newlines(self):
        self.assertEqual(count_words("a\nb\nc"), 3)


if __name__ == "__main__":
    unittest.main()
