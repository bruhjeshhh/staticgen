from enum import Enum
import re


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block):
    lines = block.split("\n")

    # 1. Code block (must start AND end with ```)
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE

    # 2. Heading (1–6 #'s followed by a space)
    if re.match(r"#{1,6} ", block):
        return BlockType.HEADING

    # 3. Quote block (every line starts with >)
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # 4. Unordered list (every line starts with "- ")
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # 5. Ordered list (1. 2. 3. ...)
    ordered = True
    for i, line in enumerate(lines, start=1):
        if not line.startswith(f"{i}. "):
            ordered = False
            break
    if ordered:
        return BlockType.ORDERED_LIST

    # 6. Default
    return BlockType.PARAGRAPH