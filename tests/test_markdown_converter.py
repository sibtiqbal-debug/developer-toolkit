
import unittest
from tools.markdown_converter import markdown_to_html


class TestMarkdownConverter(unittest.TestCase):

    def test_heading(self):
        result = markdown_to_html("# Hello")
        self.assertIn("<h1>Hello</h1>", result)

    def test_paragraph(self):
        result = markdown_to_html("Hello world")
        self.assertIn("<p>Hello world</p>", result)

    def test_bold_text(self):
        result = markdown_to_html("**bold**")
        self.assertIn("<strong>bold</strong>", result)

    def test_italic_text(self):
        result = markdown_to_html("*italic*")
        self.assertIn("<em>italic</em>", result)

    def test_unordered_list(self):
        result = markdown_to_html("- Apple\n- Banana")
        self.assertIn("<ul>", result)
        self.assertIn("<li>Apple</li>", result)
        self.assertIn("<li>Banana</li>", result)

    def test_empty_text(self):
        self.assertEqual(markdown_to_html(""), "")

    def test_multiple_headings(self):
        result = markdown_to_html("# Title\n\n## Subtitle")
        self.assertIn("<h1>Title</h1>", result)
        self.assertIn("<h2>Subtitle</h2>", result)

    def test_ordered_list(self):
        result = markdown_to_html("1. First\n2. Second")
        self.assertIn("<ol>", result)
        self.assertIn("<li>First</li>", result)
        self.assertIn("<li>Second</li>", result)

    def test_inline_code(self):
        result = markdown_to_html("Use `print()` here")
        self.assertIn("<code>print()</code>", result)

    def test_fenced_code_block(self):
        result = markdown_to_html("```python\nprint('Hello')\n```")
        self.assertIn("<pre><code>", result)
        self.assertIn("print('Hello')", result)
        self.assertIn("</code></pre>", result)

    def test_safe_link(self):
        result = markdown_to_html("[Example](https://example.com)")
        self.assertIn('<a href="https://example.com">Example</a>', result)

    def test_unsafe_link(self):
        result = markdown_to_html("[Click](javascript:alert)")
        self.assertNotIn("<a href=", result)

    def test_html_escaping(self):
        result = markdown_to_html("<script>alert('test')</script>")
        self.assertNotIn("<script>", result)
        self.assertIn("&lt;script&gt;", result)

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            markdown_to_html(123)

    def test_unclosed_code_block(self):
        result = markdown_to_html("```\nprint('Hello')")
        self.assertIn("<pre><code>", result)
        self.assertIn("print('Hello')", result)
        self.assertIn("</code></pre>", result)


if __name__ == "__main__":
    unittest.main()
