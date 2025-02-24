import unittest
from unittest.mock import patch
from src.greeting import greet

class TestGreeting(unittest.TestCase):
    def test_greet_return(self):
        # Note: This test assumes that greet() returns a string instead of printing it.
        # In a real-world scenario, we would refactor greet() to return the greeting.
        expected_greeting = "Hello, this is the first time!"
        self.assertEqual(greet(), expected_greeting)

    def test_greet_print(self):
        expected_greeting = "Hello, this is the first time!"
        with patch('builtins.print') as mock_print:
            greet()
            mock_print.assert_called_once_with(expected_greeting)

if __name__ == '__main__':
    unittest.main()