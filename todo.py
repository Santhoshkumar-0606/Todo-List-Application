
def load_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        tasks = []

    return tasks


def save_tasks(tasks):
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    print("\n========== YOUR TO-DO LIST ==========")

    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

    print("====================================")


def add_task(tasks):
    task = input("Enter your new task: ").strip()

    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


def remove_task(tasks):
    if not tasks:
        print("No tasks available to remove.")
        return

    view_tasks(tasks)

    try:
        choice = int(input("Enter task number to remove: "))

        if 1 <= choice <= len(tasks):
            removed_task = tasks.pop(choice - 1)
            save_tasks(tasks)
            print("Task removed successfully:", removed_task)
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number.")


def todo_app():
    tasks = load_tasks()

    while True:
        print("\n========== TO-DO LIST APPLICATION ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        print("============================================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            save_tasks(tasks)
            print("Thank you for using To-Do List Application!")
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


if __name__ == "__main__":
    todo_app()
