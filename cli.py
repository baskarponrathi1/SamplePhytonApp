"""
cli.py - Command-line interface and display functions
"""

from manager import TaskManager

manager = TaskManager()


def show_menu():
    print("\n╔══════════════════════════╗")
    print("║     📝 To-Do List App    ║")
    print("╠══════════════════════════╣")
    print("║  1. View all tasks       ║")
    print("║  2. View pending only    ║")
    print("║  3. Add a task           ║")
    print("║  4. Mark task as done    ║")
    print("║  5. Delete a task        ║")
    print("║  6. Show stats           ║")
    print("║  7. Exit                 ║")
    print("╚══════════════════════════╝")


def view_tasks(filter_done=None):
    tasks = manager.get_all(filter_done=filter_done)
    if not tasks:
        print("\n📋 No tasks found.")
        return
    label = "Pending Tasks" if filter_done is False else "All Tasks"
    print(f"\n📋 {label}:")
    for task in tasks:
        print(f"   {task}")


def add_task():
    title = input("\nTask title: ").strip()
    if not title:
        print("⚠️  Title cannot be empty.")
        return
    print("Priority: [1] Low  [2] Normal  [3] High")
    priority_map = {"1": "low", "2": "normal", "3": "high"}
    choice = input("Choose priority (default: 2): ").strip() or "2"
    priority = priority_map.get(choice, "normal")
    task = manager.add_task(title, priority)
    print(f"✅ Added: {task}")


def mark_done():
    view_tasks(filter_done=False)
    try:
        task_id = int(input("\nEnter task ID to mark done: "))
        task = manager.mark_done(task_id)
        print(f"🎉 Marked done: {task}")
    except ValueError as e:
        print(f"⚠️  {e}")


def delete_task():
    view_tasks()
    try:
        task_id = int(input("\nEnter task ID to delete: "))
        task = manager.delete_task(task_id)
        print(f"🗑️  Deleted: '{task.title}'")
    except ValueError as e:
        print(f"⚠️  {e}")


def show_stats():
    s = manager.stats()
    print(f"\n📊 Stats — Total: {s['total']}  |  Done: {s['done']}  |  Pending: {s['pending']}")
