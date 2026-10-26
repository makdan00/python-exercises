tasks = []

while True:
    print("\nTO-DO LIST MENU")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Remove a task")
    print("4. Mark a task as done")
    print("5. Quit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        new_task = input("Enter the task description: ").strip()
        if new_task:
            new_task = "[ ] " + new_task
            tasks.append(new_task)
            print(f"Task '{new_task}' added successfully.")
        else:
            print("Task description cannot be empty.")
            
    elif choice == "2":
        if not tasks:
            print("Your to-do list is currently empty.")
        else:
            print("\nYour Current Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
                
    elif choice == "3":
        if not tasks:
            print("There are no tasks to remove.")
        else:
            print("\nYour Current Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
                
            try:
                task_num = int(input("Enter the number of the task to remove: "))
                if 1 <= task_num <= len(tasks):
                    removed = tasks.pop(task_num - 1)
                    print(f"Removed task: '{removed}'")
                else:
                    print("Invalid task number. Please try again.")
            except ValueError:
                print("Please enter a valid number.")
    elif choice == "4":
        if not tasks:
            print("Your to-do list is currently empty.")
        else:
            print("\nYour Current Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_num = int(input("Enter the number of the task to be marked: "))
                if 1 <= task_num <= len(tasks):
                    tasks[task_num -1] = "[x] " + tasks[task_num-1][4:]
                    print(f"task {task_num} marked as done.")
                else:
                    print("Invalid task number. Please try again.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "5":
        print("Goodbye!")
        break
        
    else:
        print("Invalid choice. Please choose a valid menu option.")

