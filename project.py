import os
from typing import List, Tuple

TASKS_FILE = "tasks.txt"


def load_tasks() -> List[Tuple[int, str, str, str]]:
    """Load tasks from the file."""
    tasks = []
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    task_id, desc, deadline, status = parts
                    tasks.append((int(task_id), desc, deadline, status))
    return tasks


def save_tasks(tasks: List[Tuple[int, str, str, str]]) -> None:
    """Save all tasks to the file."""
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(f"{task[0]},{task[1]},{task[2]},{task[3]}\n")


def add_task(tasks: List[Tuple[int, str, str, str]]) -> None:
    """Add a new task."""
    desc = input("Enter task description: ").strip()
    deadline = input("Enter deadline (YYYY-MM-DD): ").strip()
    task_id = max([t[0] for t in tasks], default=0) + 1
    tasks.append((task_id, desc, deadline, "Pending"))
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks: List[Tuple[int, str, str, str]]) -> None:
    """Display all tasks grouped by status."""
    pending = [t for t in tasks if t[3] == "Pending"]
    completed = [t for t in tasks if t[3] == "Completed"]

    print("\nTo-Do List:")

    print("[Pending]")
    if pending:
        for t in pending:
            print(f"{t[0]}. {t[1]} - Deadline: {t[2]}")
    else:
        print("No pending tasks.")

    print("\n[Completed]")
    if completed:
        for t in completed:
            print(f"{t[0]}. {t[1]} - Deadline: {t[2]}")
    else:
        print("No tasks completed yet.")


def edit_task(tasks: List[Tuple[int, str, str, str]]) -> None:
    """Edit task description or deadline."""
    try:
        task_id = int(input("Enter task ID to edit: "))
        for i, t in enumerate(tasks):
            if t[0] == task_id:
                new_desc = input(f"Enter new description (leave blank to keep '{t[1]}'): ").strip()
                new_deadline = input(f"Enter new deadline (leave blank to keep '{t[2]}'): ").strip()
                tasks[i] = (
                    t[0],
                    new_desc if new_desc else t[1],
                    new_deadline if new_deadline else t[2],
                    t[3],
                )
                save_tasks(tasks)
                print("Task updated successfully!")
                return
        print("Task not found.")
    except ValueError:
        print("Invalid input.")


def delete_task(tasks: List[Tuple[int, str, str, str]]) -> None:
    """Delete a task by ID."""
    try:
        task_id = int(input("Enter task ID to delete: "))
        tasks = [t for t in tasks if t[0] != task_id]
        save_tasks(tasks)
        print("Task deleted successfully!")
    except ValueError:
        print("Invalid input.")
    return tasks


def mark_completed(tasks: List[Tuple[int, str, str, str]]) -> None:
    """Mark a task as completed by ID."""
    try:
        task_id = int(input("Enter task ID to mark as completed: "))
        for i, t in enumerate(tasks):
            if t[0] == task_id:
                tasks[i] = (t[0], t[1], t[2], "Completed")
                save_tasks(tasks)
                print("Task marked as completed!")
                return
        print("Task not found.")
    except ValueError:
        print("Invalid input.")


def main() -> None:
    """Main menu loop."""
    tasks = load_tasks()

    while True:
        print("\nWelcome to To-Do List Manager!")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Edit Task")
        print("4. Delete Task")
        print("5. Mark Task as Completed")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            edit_task(tasks)
        elif choice == "4":
            tasks = delete_task(tasks)
        elif choice == "5":
            mark_completed(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
