# To-Do List (CLI)

tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("No tasks found.")
    else:
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            print(i + 1, "-", tasks[i])


while True:
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. View Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added.")

    elif choice == '2':
        show_tasks()
        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print("Deleted:", removed)
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

    elif choice == '3':
        show_tasks()

    elif choice == '4':
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")