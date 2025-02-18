import unittest
from unittest.mock import patch, MagicMock
import json
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app import app
from backend.models import Task, InnerTask
from backend.services import TodoService
from backend.utils.logger import Logger

class TestTodoListApp(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    @patch('backend.services.Database')
    def test_get_all_tasks(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.get_all_tasks.return_value = [
            Task(id=1, text='Task 1', check=False),
            Task(id=2, text='Task 2', check=True)
        ]

        response = self.app.get('/tasks')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['text'], 'Task 1')
        self.assertEqual(data[1]['check'], True)

    @patch('backend.services.Database')
    def test_add_task(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.add_task.return_value = Task(id=1, text='New Task', check=False)

        response = self.app.post('/tasks', json={'text': 'New Task'})
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['text'], 'New Task')
        self.assertEqual(data['check'], False)

    @patch('backend.services.Database')
    def test_delete_task(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.delete_task.return_value = True

        response = self.app.delete('/tasks/1')
        self.assertEqual(response.status_code, 204)

    @patch('backend.services.Database')
    def test_toggle_task(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.toggle_task_check.return_value = Task(id=1, text='Task 1', check=True)

        response = self.app.put('/tasks/1/toggle')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['check'], True)

    @patch('backend.services.Database')
    def test_add_inner_task(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.add_inner_task.return_value = InnerTask(id=1, main_text='Inner Task', check=False, parent_task_id=1)

        response = self.app.post('/tasks/1/inner', json={'text': 'Inner Task'})
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['main_text'], 'Inner Task')
        self.assertEqual(data['check'], False)

    @patch('backend.services.Database')
    def test_delete_inner_task(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.delete_inner_task.return_value = True

        response = self.app.delete('/tasks/1/inner/1')
        self.assertEqual(response.status_code, 204)

    @patch('backend.services.Database')
    def test_toggle_inner_task(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.toggle_inner_task_check.return_value = InnerTask(id=1, main_text='Inner Task', check=True, parent_task_id=1)

        response = self.app.put('/tasks/1/inner/1/toggle')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['check'], True)

    @patch('backend.services.Database')
    def test_delete_all_tasks(self, mock_db):
        mock_db_instance = mock_db.return_value
        mock_db_instance.delete_all_tasks.return_value = True

        response = self.app.delete('/tasks/delete_all')
        self.assertEqual(response.status_code, 204)

    @patch('backend.utils.logger.logging')
    def test_logger(self, mock_logging):
        logger = Logger()
        logger.debug('Debug message')
        logger.info('Info message')
        logger.warning('Warning message')
        logger.error('Error message')
        logger.critical('Critical message')

        mock_logging.getLogger.assert_called_once_with('todo_app')
        mock_logger = mock_logging.getLogger.return_value
        mock_logger.debug.assert_called_once_with('Debug message')
        mock_logger.info.assert_called_once_with('Info message')
        mock_logger.warning.assert_called_once_with('Warning message')
        mock_logger.error.assert_called_once_with('Error message')
        mock_logger.critical.assert_called_once_with('Critical message')

class TestTodoService(unittest.TestCase):

    @patch('backend.services.Database')
    def setUp(self, mock_db):
        self.mock_db = mock_db.return_value
        self.todo_service = TodoService()

    def test_get_all_tasks(self):
        self.mock_db.get_all_tasks.return_value = [
            Task(id=1, text='Task 1', check=False),
            Task(id=2, text='Task 2', check=True)
        ]
        tasks = self.todo_service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].text, 'Task 1')
        self.assertEqual(tasks[1].check, True)

    def test_add_task(self):
        self.mock_db.add_task.return_value = Task(id=1, text='New Task', check=False)
        new_task = self.todo_service.add_task('New Task')
        self.assertIsNotNone(new_task)
        self.assertEqual(new_task.text, 'New Task')
        self.assertEqual(new_task.check, False)

    def test_delete_task(self):
        self.mock_db.delete_task.return_value = True
        result = self.todo_service.delete_task('Task to delete')
        self.assertTrue(result)

    def test_toggle_task_check(self):
        self.mock_db.toggle_task_check.return_value = True
        result = self.todo_service.toggle_task_check('Task to toggle')
        self.assertTrue(result)

    def test_add_inner_task(self):
        self.mock_db.add_inner_task.return_value = InnerTask(id=1, main_text='Inner Task', check=False, parent_task_id=1)
        new_inner_task = self.todo_service.add_inner_task('Upper Task', 'Inner Task')
        self.assertIsNotNone(new_inner_task)
        self.assertEqual(new_inner_task.main_text, 'Inner Task')
        self.assertEqual(new_inner_task.check, False)

    def test_delete_inner_task(self):
        self.mock_db.delete_inner_task.return_value = True
        result = self.todo_service.delete_inner_task('Upper Task', 'Inner Task to delete')
        self.assertTrue(result)

    def test_toggle_inner_task_check(self):
        self.mock_db.toggle_inner_task_check.return_value = True
        result = self.todo_service.toggle_inner_task_check('Upper Task', 'Inner Task to toggle')
        self.assertTrue(result)

    def test_delete_all_tasks(self):
        self.mock_db.delete_all_tasks.return_value = True
        result = self.todo_service.delete_all_tasks()
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()