from htmlnode import HTMLNode, LeafNode
from textnode import TextNode, TextType, text_node_to_html_node, text_to_textnodes
from markdown_blocks import markdown_to_blocks
from block import BlockType, block_to_block_type

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []

    for tn in text_nodes:
        html_nodes.append(text_node_to_html_node(tn))

    return html_nodes


def heading_to_html(block):
    level = len(block.split(" ")[0])  # number of #
    text = block[level + 1 :]         # skip "# "
    return HTMLNode(
        tag=f"h{level}",
        children=text_to_children(text),
    )


def paragraph_to_html(block):
    return HTMLNode(
        tag="p",
        children=text_to_children(block),
    )


def quote_to_html(block):
    lines = [line[1:].lstrip() for line in block.split("\n")]
    text = " ".join(lines)

    return HTMLNode(
        tag="blockquote",
        children=text_to_children(text),
    )



def unordered_list_to_html(block):
    items = block.split("\n")
    children = []

    for item in items:
        text = item[2:]  # remove "- "
        children.append(
            HTMLNode("li", children=text_to_children(text))
        )

    return HTMLNode("ul", children=children)


def ordered_list_to_html(block):
    items = block.split("\n")
    children = []

    for item in items:
        text = item.split(". ", 1)[1]
        children.append(
            HTMLNode("li", children=text_to_children(text))
        )

    return HTMLNode("ol", children=children)


def code_block_to_html(block):
    code = block[3:-3].strip()

    code_node = text_node_to_html_node(
        TextNode(code, TextType.TEXT)
    )

    return HTMLNode(
        tag="pre",
        children=[
            HTMLNode(tag="code", children=[code_node])
        ],
    )


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.HEADING:
            children.append(heading_to_html(block))

        elif block_type == BlockType.PARAGRAPH:
            children.append(paragraph_to_html(block))

        elif block_type == BlockType.QUOTE:
            children.append(quote_to_html(block))

        elif block_type == BlockType.UNORDERED_LIST:
            children.append(unordered_list_to_html(block))

        elif block_type == BlockType.ORDERED_LIST:
            children.append(ordered_list_to_html(block))

        elif block_type == BlockType.CODE:
            children.append(code_block_to_html(block))

        else:
            raise Exception("Unknown block type")

    return HTMLNode(tag="div", children=children)


