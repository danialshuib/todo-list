# 📝 Simple To-Do List App

tasks = []  # this will store our tasks

def show_menu():
    print("\n=== To-Do List ===")
    print("1. View tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        if not tasks:
            print("No tasks yet! 🎉")
        else:
            print("\nYour tasks:")
            for i, task in enumerate(tasks, start=1):
                status = "✅" if task["done"] else "❌"
                print(f"{i}. {task['task']} {status}")

    elif choice == "2":
        new_task = input("Enter a new task: ")
        tasks.append({"task": new_task, "done": False})
        print(f"Task '{new_task}' added! ✔")

    elif choice == "3":
        task_num = int(input("Enter task number to mark as done: ")) - 1
        if 0 <= task_num < len(tasks):
            tasks[task_num]["done"] = True
            print(f"Task '{tasks[task_num]['task']}' marked as done ✅")
        else:
            print("Invalid task number.")

    elif choice == "4":
        task_num = int(input("Enter task number to delete: ")) - 1
        if 0 <= task_num < len(tasks):
            removed = tasks.pop(task_num)
            print(f"Task '{removed['task']}' deleted 🗑️")
        else:
            print("Invalid task number.")

    elif choice == "5":
        print("Goodbye! 👋")
        break

    else:
        print("Invalid choice. Please pick a number between 1-5.")
