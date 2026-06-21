"""
storage.py - Handles saving and loading tasks from a JSON file
"""

import json
import os
from models import Task

STORAGE_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file. Returns a list of Task objects."""
    if not os.path.exists(STORAGE_FILE):
        return []
    try:
        with open(STORAGE_FILE, "r") as f:
            data = json.load(f)
            return [Task.from_dict(item) for item in data]
    except (json.JSONDecodeError, KeyError):
        print("⚠️  Could not read saved tasks. Starting fresh.")
        return []


def save_tasks(tasks):
    """Save a list of Task objects to the JSON file."""
    with open(STORAGE_FILE, "w") as f:
        json.dump([task.to_dict() for task in tasks], f, indent=2)


def next_id(tasks):
    """Generate the next available task ID."""
    if not tasks:
        return 1
    return max(task.task_id for task in tasks) + 1
