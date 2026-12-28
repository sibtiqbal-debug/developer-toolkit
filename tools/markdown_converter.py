
"""A lightweight and safe Markdown-to-HTML converter."""

import re
import html


def convert_inline(text):
    """Convert inline Markdown formatting to HTML."""

    text = html.escape(text)

    # Inline code
    text = re.sub(
        r"`([^`]+)`",
        r"<code>\1</code>",
        text
    )

    # Bold
    text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<strong>\1</strong>",
        text
    )

    # Italic
    text = re.sub(
        r"\*(.+?)\*",
        r"<em>\1</em>",
        text
    )

    # Links (only safe URL schemes)
    def replace_link(match):
        label = match.group(1)
        url = html.unescape(match.group(2).strip())

        if not re.match(r"^(https?://|mailto:)", url):
            return label

        safe_url = html.escape(url, quote=True)
        return f'<a href="{safe_url}">{label}</a>'

    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        replace_link,
        text
    )

    return text


def markdown_to_html(markdown_text):
    """Convert basic Markdown syntax into HTML."""

    if not isinstance(markdown_text, str):
        raise TypeError("Input must be a string.")

    lines = markdown_text.splitlines()
    output = []
    paragraph = []
    list_type = None
    in_code_block = False
    code_lines = []

    def flush_paragraph():
        if paragraph:
            content = " ".join(paragraph)
            output.append(
                f"<p>{convert_inline(content)}</p>"
            )
            paragraph.clear()

    def close_list():
        nonlocal list_type

        if list_type:
            output.append(f"</{list_type}>")
            list_type = None

    for line in lines:
        stripped = line.strip()

        # Fenced code blocks
        if stripped.startswith("```"):
            flush_paragraph()
            close_list()

            if in_code_block:
                output.append(
                    "<pre><code>"
                    + html.escape("\n".join(code_lines))
                    + "</code></pre>"
                )
                code_lines.clear()
                in_code_block = False
            else:
                in_code_block = True

            continue

        if in_code_block:
            code_lines.append(line)
            continue

        # Blank lines
        if not stripped:
            flush_paragraph()
            close_list()
            continue

        # Headings
        heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)

        if heading:
            flush_paragraph()
            close_list()

            level = len(heading.group(1))
            content = convert_inline(heading.group(2))

            output.append(
                f"<h{level}>{content}</h{level}>"
            )
            continue

        # Unordered lists
        unordered = re.match(r"^[-*+]\s+(.+)$", stripped)

        # Ordered lists
        ordered = re.match(r"^\d+\.\s+(.+)$", stripped)

        if unordered or ordered:
            flush_paragraph()

            new_type = "ul" if unordered else "ol"

            if list_type != new_type:
                close_list()
                output.append(f"<{new_type}>")
                list_type = new_type

            content = unordered.group(1) if unordered else ordered.group(1)

            output.append(
                f"<li>{convert_inline(content)}</li>"
            )
            continue

        # Regular paragraph
        close_list()
        paragraph.append(stripped)

    flush_paragraph()
    close_list()

    # Handle an unclosed code block
    if in_code_block:
        output.append(
            "<pre><code>"
            + html.escape("\n".join(code_lines))
            + "</code></pre>"
        )

    return "\n".join(output)


if __name__ == "__main__":
    sample = """# Hello World

This is **bold** and *italic* text.

- First item
- Second item

[OpenAI](https://openai.com)
"""

    print(markdown_to_html(sample))
