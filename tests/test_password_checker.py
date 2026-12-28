
import unittest

from tools.password_checker import check_password


class TestPasswordChecker(unittest.TestCase):

    def test_very_weak_password(self):
        result = check_password("abc")
        self.assertEqual(result["strength"], "Very Weak")

    def test_strong_password(self):
        result = check_password("MyStrongPass123!")
        self.assertEqual(result["strength"], "Very Strong")

    def test_missing_uppercase(self):
        result = check_password("mystrongpass123!")
        self.assertFalse(result["checks"]["uppercase"])

    def test_missing_digits(self):
        result = check_password("MyStrongPassword!")
        self.assertFalse(result["checks"]["digits"])

    def test_missing_symbols(self):
        result = check_password("MyStrongPassword123")
        self.assertFalse(result["checks"]["symbols"])

    def test_suggestions_returned(self):
        result = check_password("abc")
        self.assertGreater(len(result["suggestions"]), 0)


if __name__ == "__main__":
    unittest.main()
