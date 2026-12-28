
import unittest
import string

from tools.password_generator import generate_password


class TestPasswordGenerator(unittest.TestCase):

    def test_default_length(self):
        password = generate_password()
        self.assertEqual(len(password), 16)

    def test_custom_length(self):
        password = generate_password(length=24)
        self.assertEqual(len(password), 24)

    def test_all_character_types(self):
        password = generate_password(length=32)
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertTrue(any(c in "!@#$%^&*()-_=+[]{}?" for c in password))

    def test_no_symbols(self):
        password = generate_password(
            length=20,
            use_symbols=False
        )
        self.assertTrue(all(c.isalnum() for c in password))

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_password(length=0)

    def test_no_character_types(self):
        with self.assertRaises(ValueError):
            generate_password(
                use_upper=False,
                use_lower=False,
                use_digits=False,
                use_symbols=False
            )


if __name__ == "__main__":
    unittest.main()
