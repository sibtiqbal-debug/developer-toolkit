
import unittest
import json

from tools.json_formatter import format_json


class TestJSONFormatter(unittest.TestCase):

    def test_pretty_formatting(self):
        result = format_json('{"name":"John","age":22}')
        self.assertIn('\n', result)
        self.assertEqual(json.loads(result)["name"], "John")

    def test_minification(self):
        result = format_json(
            '{"name": "John", "age": 22}',
            minify=True
        )
        self.assertEqual(result, '{"name":"John","age":22}')

    def test_sort_keys(self):
        result = format_json(
            '{"z":1,"a":2}',
            sort_keys=True
        )
        self.assertLess(result.index('"a"'), result.index('"z"'))

    def test_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            format_json('{"name": }')

    def test_empty_object(self):
        self.assertEqual(format_json('{}'), '{}')


if __name__ == "__main__":
    unittest.main()
