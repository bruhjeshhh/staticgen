import unittest
from markdown_extract import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_no_h1(self):
        with self.assertRaises(Exception):
            extract_title("## Hello")

    def test_no_header(self):
        with self.assertRaises(Exception):
            extract_title("Just some text")

    def test_h1_with_content(self):
        self.assertEqual(extract_title("# Title\nSome content here"), "Title")


if __name__ == "__main__":
    unittest.main()
