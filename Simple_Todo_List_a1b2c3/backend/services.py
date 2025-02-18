from typing import List, Dict, Union
from models import Task, InnerTask
from database import Database
from utils.logger import Logger

class TodoService:
    def __init__(self):
        self.db = Database()
        self.logger = Logger()

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all main tasks from the database.
        
        Returns:
            List[Task]: A list of all main tasks.
        """
        return self.db.get_all_tasks()

    def get_inner_tasks(self, upper_task_text: str) -> List[InnerTask]:
        """
        Retrieve all inner tasks for a given main task.
        
        Args:
            upper_task_text (str): The text of the main task.
        
        Returns:
            List[InnerTask]: A list of inner tasks for the given main task.
        """
        return self.db.get_inner_tasks(upper_task_text)

    def add_task(self, task_text: str) -> Union[Task, None]:
        """
        Add a new main task to the database.
        
        Args:
            task_text (str): The text of the new task.
        
        Returns:
            Union[Task, None]: The newly created task if successful, None if the task already exists.
        """
        if not task_text:
            return None

        existing_tasks = self.get_all_tasks()
        if any(task.text == task_text for task in existing_tasks):
            self.logger.warning(f"Task '{task_text}' already exists")
            return None

        new_task = Task(text=task_text, check=False)
        return self.db.add_task(new_task)

    def add_inner_task(self, upper_task_text: str, inner_task_text: str) -> Union[InnerTask, None]:
        """
        Add a new inner task to a main task.
        
        Args:
            upper_task_text (str): The text of the main task.
            inner_task_text (str): The text of the new inner task.
        
        Returns:
            Union[InnerTask, None]: The newly created inner task if successful, None if the task already exists.
        """
        if not inner_task_text:
            return None

        existing_inner_tasks = self.get_inner_tasks(upper_task_text)
        if any(task.main_text == inner_task_text for task in existing_inner_tasks):
            self.logger.warning(f"Inner task '{inner_task_text}' already exists for '{upper_task_text}'")
            return None

        new_inner_task = InnerTask(upper_task_text=upper_task_text, main_text=inner_task_text, check=False)
        return self.db.add_inner_task(new_inner_task)

    def delete_task(self, task_text: str) -> bool:
        """
        Delete a main task and all its inner tasks.
        
        Args:
            task_text (str): The text of the task to delete.
        
        Returns:
            bool: True if the task was deleted, False otherwise.
        """
        deleted = self.db.delete_task(task_text)
        if deleted:
            self.db.delete_inner_tasks_for_upper_task(task_text)
        return deleted

    def delete_inner_task(self, upper_task_text: str, inner_task_text: str) -> bool:
        """
        Delete an inner task.
        
        Args:
            upper_task_text (str): The text of the main task.
            inner_task_text (str): The text of the inner task to delete.
        
        Returns:
            bool: True if the inner task was deleted, False otherwise.
        """
        return self.db.delete_inner_task(upper_task_text, inner_task_text)

    def toggle_task_check(self, task_text: str) -> bool:
        """
        Toggle the check status of a main task.
        
        Args:
            task_text (str): The text of the task to toggle.
        
        Returns:
            bool: True if the task was toggled, False otherwise.
        """
        return self.db.toggle_task_check(task_text)

    def toggle_inner_task_check(self, upper_task_text: str, inner_task_text: str) -> bool:
        """
        Toggle the check status of an inner task.
        
        Args:
            upper_task_text (str): The text of the main task.
            inner_task_text (str): The text of the inner task to toggle.
        
        Returns:
            bool: True if the inner task was toggled, False otherwise.
        """
        return self.db.toggle_inner_task_check(upper_task_text, inner_task_text)

    def delete_all_tasks(self) -> bool:
        """
        Delete all main tasks and their inner tasks.
        
        Returns:
            bool: True if all tasks were deleted, False otherwise.
        """
        return self.db.delete_all_tasks()