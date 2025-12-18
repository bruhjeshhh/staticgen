import unittest
from block import BlockType
from block import block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(
            block_to_block_type("# Heading"),
            BlockType.HEADING
        )

    def test_code(self):
        self.assertEqual(
            block_to_block_type("```\ncode\n```"),
            BlockType.CODE
        )

    def test_quote(self):
        self.assertEqual(
            block_to_block_type("> quote\n> more quote"),
            BlockType.QUOTE
        )

    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- one\n- two\n- three"),
            BlockType.UNORDERED_LIST
        )

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. one\n2. two\n3. three"),
            BlockType.ORDERED_LIST
        )

    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type("Just a normal paragraph."),
            BlockType.PARAGRAPH
        )
