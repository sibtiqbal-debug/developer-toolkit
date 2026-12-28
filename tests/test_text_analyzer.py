
import unittest

from tools.text_analyzer import analyze_text


class TestTextAnalyzer(unittest.TestCase):

    def test_word_count(self):
        result = analyze_text("Hello world")
        self.assertEqual(result["words"], 2)

    def test_character_count(self):
        result = analyze_text("Hello")
        self.assertEqual(result["characters"], 5)

    def test_sentence_count(self):
        result = analyze_text("Hello. How are you?")
        self.assertEqual(result["sentences"], 2)

    def test_empty_text(self):
        result = analyze_text("")
        self.assertEqual(result["words"], 0)
        self.assertEqual(result["sentences"], 0)

    def test_reading_time(self):
        result = analyze_text("Hello " * 200)
        self.assertEqual(result["reading_time_minutes"], 1.0)


if __name__ == "__main__":
    unittest.main()
