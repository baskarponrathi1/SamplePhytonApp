"""
main.py - Entry point for the To-Do List App
"""

from cli import show_menu, view_tasks, add_task, mark_done, delete_task, show_stats


def main():
    print("\n👋 Welcome to your To-Do List App!")
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()
        actions = {
            "1": lambda: view_tasks(),
            "2": lambda: view_tasks(filter_done=False),
            "3": add_task,
            "4": mark_done,
            "5": delete_task,
            "6": show_stats,
        }
        if choice == "7":
            print("\n👋 Goodbye! Stay productive!\n")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("⚠️  Invalid choice. Enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
