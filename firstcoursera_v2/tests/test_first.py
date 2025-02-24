import unittest
from unittest.mock import patch
import src.first

class TestFirst(unittest.TestCase):
    @patch('builtins.print')
    def test_main_output(self, mock_print):
        src.first.main()
        mock_print.assert_called_once_with("Hello, World!")

    def test_main_no_return(self):
        result = src.first.main()
        self.assertIsNone(result)

    @patch('src.first.__name__', '__main__')
    @patch('src.first.main')
    def test_main_called_when_script_run_directly(self, mock_main):
        import src.first
        mock_main.assert_called_once()

    @patch('src.first.__name__', 'not_main')
    @patch('src.first.main')
    def test_main_not_called_when_imported(self, mock_main):
        import importlib
        importlib.reload(src.first)
        mock_main.assert_not_called()

if __name__ == '__main__':
    unittest.main()