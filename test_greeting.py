import unittest

from greeting import greet


class TestGreet(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("World"), "Hello, World")

    def test_greet_with_different_name(self):
        self.assertEqual(greet("Alice"), "Hello, Alice")

    def test_greet_with_empty_string(self):
        self.assertEqual(greet(""), "Hello, ")


if __name__ == "__main__":
    unittest.main()
