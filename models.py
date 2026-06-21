"""
models.py - Data model for a Task
"""

class Task:
    def __init__(self, task_id, title, priority="normal"):
        self.task_id = task_id
        self.title = title
        self.priority = priority  # low, normal, high
        self.done = False

    def mark_done(self):
        self.done = True

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "priority": self.priority,
            "done": self.done,
        }

    @staticmethod
    def from_dict(data):
        task = Task(data["task_id"], data["title"], data["priority"])
        task.done = data["done"]
        return task

    def __str__(self):
        status = "✅" if self.done else "⬜"
        priority_icon = {"low": "🔵", "normal": "🟡", "high": "🔴"}.get(self.priority, "🟡")
        return f"{status} {priority_icon} [{self.task_id}] {self.title}"
