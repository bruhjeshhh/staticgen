import re


def markdown_to_blocks(markdown):
    blocks = []
    current_block = ""

    for line in markdown.split("\n"):
        if line.strip() == "":
            if current_block:
                blocks.append(current_block.strip())
                current_block = ""
        else:
            if current_block:
                current_block += "\n" + line
            else:
                current_block = line

    if current_block:
        blocks.append(current_block.strip())

    return blocks
