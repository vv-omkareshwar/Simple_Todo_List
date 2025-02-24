import unittest
from io import StringIO
import sys

# The target code (console_output.py) implementation
def print_temp_branch_message():
    """
    Prints a message indicating that we are inside the temp branch.
    """
    print("inside temp branch")

class TestConsolePrint(unittest.TestCase):
    def setUp(self):
        # Redirect stdout to a StringIO object
        self.held_output = StringIO()
        sys.stdout = self.held_output

    def tearDown(self):
        # Reset stdout
        sys.stdout = sys.__stdout__

    def test_print_temp_branch_message(self):
        # Call the function
        print_temp_branch_message()
        
        # Get the printed output
        output = self.held_output.getvalue().strip()
        
        # Assert the expected output
        self.assertEqual(output, "inside temp branch")

    def test_print_temp_branch_message_content(self):
        # Call the function
        print_temp_branch_message()
        
        # Get the printed output
        output = self.held_output.getvalue().strip()
        
        # Assert that the output is not empty
        self.assertTrue(output)
        
        # Assert that the output contains the word "branch"
        self.assertIn("branch", output)

    def test_print_temp_branch_message_called_multiple_times(self):
        # Call the function multiple times
        print_temp_branch_message()
        print_temp_branch_message()
        
        # Get the printed output
        output = self.held_output.getvalue().strip()
        
        # Assert that the message is printed twice
        expected_output = "inside temp branch\ninside temp branch"
        self.assertEqual(output, expected_output)

    def test_main_block(self):
        # Simulate running the script as main
        if __name__ == "__main__":
            print_temp_branch_message()
        
        # Get the printed output
        output = self.held_output.getvalue().strip()
        
        # Assert the expected output
        self.assertEqual(output, "inside temp branch")

if __name__ == "__main__":
    unittest.main()