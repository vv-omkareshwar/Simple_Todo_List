import unittest
from io import StringIO
import sys

# Mock implementation of the target code
def main():
    """
    The main function of the application.
    Prints a welcome message to the console.
    """
    print("Hello, this is the first time running firstcoursera!")

class TestMainFunction(unittest.TestCase):
    def setUp(self):
        # Redirect stdout to a StringIO object
        self.held_output = StringIO()
        sys.stdout = self.held_output

    def tearDown(self):
        # Reset stdout
        sys.stdout = sys.__stdout__

    def test_main_output(self):
        """Test if the main function prints the correct message"""
        main()
        self.assertEqual(
            self.held_output.getvalue().strip(),
            "Hello, this is the first time running firstcoursera!"
        )

    def test_main_output_case_sensitivity(self):
        """Test if the main function output is case-sensitive"""
        main()
        self.assertNotEqual(
            self.held_output.getvalue().strip().lower(),
            "hello, this is the first time running firstcoursera!"
        )

    def test_main_output_not_empty(self):
        """Test if the main function output is not empty"""
        main()
        self.assertTrue(len(self.held_output.getvalue().strip()) > 0)

if __name__ == "__main__":
    unittest.main()