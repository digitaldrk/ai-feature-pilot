import unittest

from case_utils import swap_case


class SwapCaseTests(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(swap_case(""), "")

    def test_mixed_case(self):
        self.assertEqual(swap_case("Hello World"), "hELLO wORLD")

    def test_digits_and_punctuation(self):
        self.assertEqual(swap_case("Python3.9!"), "pYTHON3.9!")


if __name__ == "__main__":
    unittest.main()
