"""Check both arithmetic and recovery at the terminal prompts."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import calculator


class CalculatorTests(unittest.TestCase):
    def session(self, *entries):
        output = io.StringIO()
        with patch("builtins.input", side_effect=entries), redirect_stdout(output):
            calculator.main()
        return output.getvalue()

    def test_operations(self):
        for option, expected in zip("1234", [11, 7, 18, 4.5]):
            with self.subTest(option=option):
                self.assertEqual(calculator.calculate(option, 9, 2), expected)

    def test_retain_first_number(self):
        result = self.session("4", "9", "abc", "2", "5")
        self.assertIn("Invalid number", result)
        self.assertIn("Result: 4.5", result)

    def test_signed_decimals(self):
        self.assertIn("Result: -0.25", self.session("1", "-.5", "+0.25", "5"))

    def test_zero_then_success(self):
        result = self.session("4", "1", "0", "1", "2", "3", "5")
        self.assertIn("Cannot divide by zero", result)
        self.assertIn("Result: 5", result)

    def test_bad_menu_and_numbers(self):
        result = self.session("x", "1", "NaN", "inf", "1e3", "4", "2", "5")
        self.assertIn("Invalid option", result)
        self.assertEqual(result.count("Invalid number"), 3)
        self.assertIn("Result: 6", result)

    def test_overflow(self):
        self.assertIn("too large", self.session("3", "9" * 308 + ".0", "10", "5"))

    def test_quit(self):
        self.assertIn("End of program", self.session("5"))
