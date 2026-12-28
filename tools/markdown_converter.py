
import html
import re


def convert_inline(text):
    """Convert supported inline Markdown elements to HTML."""
    text = html.escape(text)

    # Inline code
    text = re.sub(
        r"`([^`]+)`",
        lambda match: f"<code>{match.group(1)}</code>",
        text,
    )

    # Bold
    text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<strong>\1</strong>",
        text,
    )

    # Italic
    text = re.sub(
        r"\*(.+?)\*",
        r"<em>\1</em>",
        text,
    )

    # Links
    def replace_link(match):
        label = match.group(1)
        url = html.unescape(match.group(2))

        if url.startswith(("http://", "https://", "mailto:")):
            safe_url = html.escape(url, quote=True)
            return f'<a href="{safe_url}">{label}</a>'

        return label

    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        replace_link,
        text,
    )

    return text


def markdown_to_html(markdown_text):
    """Convert a basic subset of Markdown into HTML."""
    if not isinstance(markdown_text, str):
        raise TypeError("markdown_text must be a string")

    lines = markdown_text.splitlines()
    html_lines = []
    paragraph_lines = []
    in_code_block = False
    code_lines = []
    list_type = None

    def close_list():
        nonlocal list_type

        if list_type:
            html_lines.append(f"</{list_type}>")
            list_type = None

    def flush_paragraph():
        if paragraph_lines:
            paragraph = " ".join(paragraph_lines)
            html_lines.append(f"<p>{convert_inline(paragraph)}</p>")
            paragraph_lines.clear()

    for line in lines:
        if line.strip().startswith("```"):
            flush_paragraph()
            close_list()

            if in_code_block:
                code = html.escape(
                    "\n".join(code_lines),
                    quote=False,
                )
                html_lines.append(f"<pre><code>{code}</code></pre>")
                code_lines.clear()
                in_code_block = False
            else:
                in_code_block = True

            continue

        if in_code_block:
            code_lines.append(line)
            continue

        heading_match = re.match(r"^(#{1,6})\s+(.+)$", line)

        if heading_match:
            flush_paragraph()
            close_list()

            level = len(heading_match.group(1))
            content = convert_inline(heading_match.group(2))
            html_lines.append(
                f"<h{level}>{content}</h{level}>"
            )
            continue

        unordered_match = re.match(r"^\s*[-*+]\s+(.+)$", line)
        ordered_match = re.match(r"^\s*\d+\.\s+(.+)$", line)

        if unordered_match:
            flush_paragraph()

            if list_type != "ul":
                close_list()
                html_lines.append("<ul>")
                list_type = "ul"

            html_lines.append(
                f"<li>{convert_inline(unordered_match.group(1))}</li>"
            )
            continue

        if ordered_match:
            flush_paragraph()

            if list_type != "ol":
                close_list()
                html_lines.append("<ol>")
                list_type = "ol"

            html_lines.append(
                f"<li>{convert_inline(ordered_match.group(1))}</li>"
            )
            continue

        if not line.strip():
            flush_paragraph()
            close_list()
            continue

        close_list()
        paragraph_lines.append(line.strip())

    flush_paragraph()
    close_list()

    if in_code_block:
        code = html.escape(
            "\n".join(code_lines),
            quote=False,
        )
        html_lines.append(f"<pre><code>{code}</code></pre>")

    return "\n".join(html_lines)
