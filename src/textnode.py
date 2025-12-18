from enum import Enum
# from textnode import TextNode, TextType

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"          # plain text
    BOLD = "bold"          # **bold**
    ITALIC = "italic"      # *italic*
    LINK = "link"          # [anchor text](url)
    IMAGE = "image" 
class TextNode():
    def __init__(self,text,text_type,url=""):
        self.text=text
        self.text_type=text_type
        self.url=url
    

    def __eq__(self, other):
            if not isinstance(other, TextNode):
                return False
            return (
                self.text == other.text and
                self.text_type == other.text_type and
                self.url == other.url
            )

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"
      



def text_node_to_html_node(text_node):
        if text_node.text_type == TextType.TEXT:
            return LeafNode(None, text_node.text)

        if text_node.text_type == TextType.BOLD:
            return LeafNode("b", text_node.text)

        if text_node.text_type == TextType.ITALIC:
            return LeafNode("i", text_node.text)

        if text_node.text_type == TextType.CODE:
            return LeafNode("code", text_node.text)

        if text_node.text_type == TextType.LINK:
            return LeafNode(
                "a",
                text_node.text,
                {"href": text_node.url}
            )

        if text_node.text_type == TextType.IMAGE:
            return LeafNode(
                "img",
                "",
                {
                    "src": text_node.url,
                    "alt": text_node.text
                }
            )

        raise Exception(f"Unknown TextType: {text_node.text_type}")

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []

    for node in old_nodes:
        # Only split plain text nodes
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        # Invalid markdown: missing closing delimiter
        if len(parts) % 2 == 0:
            raise Exception(
                f"Invalid markdown syntax: missing closing delimiter '{delimiter}'"
            )

        for i, part in enumerate(parts):
            if part == "":
                continue

            if i % 2 == 0:
                # Even index → normal text
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                # Odd index → formatted text
                new_nodes.append(TextNode(part, text_type))

    return new_nodes
    
def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]

    # Order matters!
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)

    return nodes