import unittest
from validator import is_valid_username


class TestValidator(unittest.TestCase):
    def test_valid_username(self):
        self.assertTrue(is_valid_username("alice99"))

    def test_too_short(self):
        self.assertFalse(is_valid_username("ab"))

    def test_non_string(self):
        self.assertFalse(is_valid_username(None))  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
