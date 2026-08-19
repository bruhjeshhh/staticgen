import os
from markdown_to_html import markdown_to_html_node
from markdown_extract import extract_title


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        markdown = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_node = markdown_to_html_node(markdown)
    content = html_node.to_html()
    title = extract_title(markdown)

    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", content)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(template)


def main():
    public_dir = "public"
    if os.path.exists(public_dir):
        import shutil
        shutil.rmtree(public_dir)
    os.makedirs(public_dir)

    static_dir = "static"
    for root, dirs, files in os.walk(static_dir):
        for file in files:
            src_path = os.path.join(root, file)
            rel_path = os.path.relpath(src_path, static_dir)
            dest_path = os.path.join(public_dir, rel_path)
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            import shutil
            shutil.copy2(src_path, dest_path)

    generate_page("content/index.md", "template.html", "public/index.html")


main()
