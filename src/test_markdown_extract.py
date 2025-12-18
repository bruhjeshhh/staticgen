import unittest
from markdown_extract import (
    extract_markdown_images,
    extract_markdown_links,
)
from textnode import TextNode,TextType
from splitter import split_nodes_image,split_nodes_link

class TestMarkdownExtraction(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches
        )

    def test_extract_multiple_markdown_images(self):
        text = (
            "Here is ![one](https://example.com/1.png) "
            "and ![two](https://example.com/2.png)"
        )
        matches = extract_markdown_images(text)
        self.assertListEqual(
            [
                ("one", "https://example.com/1.png"),
                ("two", "https://example.com/2.png"),
            ],
            matches
        )

    def test_extract_markdown_images_none(self):
        matches = extract_markdown_images("This text has no images.")
        self.assertListEqual([], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.example.com)"
        )
        self.assertListEqual(
            [("link", "https://www.example.com")],
            matches
        )

    def test_extract_multiple_markdown_links(self):
        text = (
            "Links: [Google](https://google.com) "
            "and [YouTube](https://youtube.com)"
        )
        matches = extract_markdown_links(text)
        self.assertListEqual(
            [
                ("Google", "https://google.com"),
                ("YouTube", "https://youtube.com"),
            ],
            matches
        )

    def test_extract_markdown_links_none(self):
        matches = extract_markdown_links("No links here.")
        self.assertListEqual([], matches)
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image",
                    TextType.IMAGE,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            new_nodes,
        )
