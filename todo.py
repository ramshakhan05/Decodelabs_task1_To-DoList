tasks = []
print("===== To-Do List =====")
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks")
        else:
            for task in tasks:
                print("-", task)

    elif choice == "3":
        print("Bye")
        break

    else:
        print("Invalid choice")
