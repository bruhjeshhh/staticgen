import re


def extract_markdown_images(text):
    """
    Extracts markdown images of the form:
    ![alt text](url)

    Returns:
        List of tuples: (alt_text, url)
    """
    pattern = r"!\[(.*?)\]\((.*?)\)"
    return re.findall(pattern, text)


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# ") and len(line) > 2 and line[2] != "#":
            return line[2:].strip()
    raise Exception("No h1 header found")


def extract_markdown_links(text):
    """
    Extracts markdown links of the form:
    [anchor text](url)

    Returns:
        List of tuples: (anchor_text, url)
    """
    pattern = r"\[(.*?)\]\((.*?)\)"
    return re.findall(pattern, text)
