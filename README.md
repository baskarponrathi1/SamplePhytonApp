# 📝 To-Do List App

A multi-file Python CLI application to manage tasks with priorities and persistent storage.

## Project Structure

```
todo_app/
├── main.py       # Entry point — runs the app
├── cli.py        # User interface & display functions
├── manager.py    # Business logic (add, delete, mark done)
├── models.py     # Task data model
├── storage.py    # JSON file persistence (read/write)
└── tasks.json    # Auto-created on first run
```

## How to Run

```bash
cd todo_app
python main.py
```

## Features

- ✅ Add tasks with **Low / Normal / High** priority
- 📋 View all tasks or only pending ones
- 🎉 Mark tasks as done
- 🗑️ Delete tasks
- 📊 View task statistics
- 💾 Tasks are **saved to `tasks.json`** and persist between sessions

## Concepts Demonstrated

| File | Concept |
|------|---------|
| `models.py` | OOP, class design, serialization |
| `storage.py` | File I/O, JSON handling |
| `manager.py` | Business logic, separation of concerns |
| `cli.py` | UI layer, user input handling |
| `main.py` | Entry point, menu loop |
