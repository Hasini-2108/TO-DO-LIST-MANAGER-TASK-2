# todo.py - Persistent To-Do List (local use)

TASK_FILE = "tasks.txt"

def load_tasks():
    try:
        with open(TASK_FILE, "r") as f:
            return [line.strip() for line in f]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        for t in tasks:
            f.write(t + "\n")

tasks = load_tasks()

while True:
    print("\n1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Choose (1-4): ")

    if choice == "1":
        if not tasks:
            print("No tasks yet.")
        else:
            for i, t in enumerate(tasks, 1):
                print(i, t)

    elif choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        save_tasks(tasks)
        print("Task added.")

    elif choice == "3":
        if not tasks:
            print("No tasks to remove.")
        else:
            for i, t in enumerate(tasks, 1):
                print(i, t)
            num = int(input("Enter task number to remove: "))
            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                save_tasks(tasks)
                print("Task removed.")
            else:
                print("Invalid number.")

    elif choice == "4":
        print("Goodbye! Tasks saved.")
        break

    else:
        print("Invalid choice.")
