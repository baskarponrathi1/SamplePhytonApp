"""
manager.py - Business logic for managing tasks
"""

from models import Task
from storage import load_tasks, save_tasks, next_id


class TaskManager:
    def __init__(self):
        self.tasks = load_tasks()

    def _save(self):
        save_tasks(self.tasks)

    def add_task(self, title, priority="normal"):
        if priority not in ("low", "normal", "high"):
            raise ValueError(f"Invalid priority '{priority}'. Choose: low, normal, high")
        task = Task(next_id(self.tasks), title, priority)
        self.tasks.append(task)
        self._save()
        return task

    def get_all(self, filter_done=None):
        """Return all tasks, optionally filtered by done status."""
        if filter_done is None:
            return self.tasks
        return [t for t in self.tasks if t.done == filter_done]

    def get_by_id(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def mark_done(self, task_id):
        task = self.get_by_id(task_id)
        if not task:
            raise ValueError(f"No task found with ID {task_id}")
        task.mark_done()
        self._save()
        return task

    def delete_task(self, task_id):
        task = self.get_by_id(task_id)
        if not task:
            raise ValueError(f"No task found with ID {task_id}")
        self.tasks.remove(task)
        self._save()
        return task

    def stats(self):
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t.done)
        pending = total - done
        return {"total": total, "done": done, "pending": pending}
