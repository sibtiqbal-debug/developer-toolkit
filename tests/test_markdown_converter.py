import unittest
from tools.markdown_converter import markdown_to_html


class TestMarkdownConverter(unittest.TestCase):

    def test_heading(self):
        result = markdown_to_html("# Hello")
        self.assertIn("<h1>", result)
        self.assertIn("Hello", result)

    def test_paragraph(self):
        result = markdown_to_html("Hello world")
        self.assertIn("<p>", result)
        self.assertIn("Hello world", result)

    def test_bold_text(self):
        result = markdown_to_html("**bold**")
        self.assertIn("<strong>", result)
        self.assertIn("bold", result)

    def test_italic_text(self):
        result = markdown_to_html("*italic*")
        self.assertIn("<em>", result)
        self.assertIn("italic", result)

    def test_unordered_list(self):
        result = markdown_to_html("- Apple\n- Banana")
        self.assertIn("<ul>", result)
        self.assertIn("<li>", result)

    def test_empty_text(self):
        result = markdown_to_html("")
        self.assertEqual(result, "")

    def test_multiple_headings(self):
        result = markdown_to_html("# Title\n\n## Subtitle")
        self.assertIn("<h1>", result)
        self.assertIn("<h2>", result)


if __name__ == "__main__":
    unittest.main()
