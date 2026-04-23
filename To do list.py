
import os

FILENAME = "tasks.txt"

def load_tasks():
    tasks = []
    if not os.path.exists(FILENAME):
        return tasks
    with open(FILENAME, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|", 1)
            if len(parts) != 2:
                continue  # skip malformed lines
            task, status = parts
            tasks.append({"task": task, "done": status == "True"})
    return tasks

def save_tasks(tasks):
    with open(FILENAME, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(f"{t['task']}|{t['done']}\n")

def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for i, t in enumerate(tasks, start=1):
        status = "✅" if t["done"] else "❌"
        print(f"{i}. {t['task']} [{status}]")

def add_task(tasks):
    task = input("Enter task: ").strip()
    if not task:
        print("Empty task not added.")
        return False
    tasks.append({"task": task, "done": False})
    print("Task added.")
    return True

def delete_task(tasks):
    if not tasks:
        print("No tasks to delete.")
        return False
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to delete: ").strip())
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Deleted: {removed['task']}")
            return True
    except ValueError:
        pass
    print("Invalid choice.")
    return False

def mark_complete(tasks):
    if not tasks:
        print("No tasks to mark.")
        return False
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to mark complete: ").strip())
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print(f"Marked complete: {tasks[num - 1]['task']}")
            return True
    except ValueError:
        pass
    print("Invalid choice.")
    return False

def main():
    tasks = load_tasks()

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Save Tasks")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            if add_task(tasks):
                save_tasks(tasks)
        elif choice == "3":
            if delete_task(tasks):
                save_tasks(tasks)
        elif choice == "4":
            if mark_complete(tasks):
                save_tasks(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved.")
        elif choice == "6":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()


