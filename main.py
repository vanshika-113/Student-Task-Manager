tasks = []

def add_task(task):
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks found.")
        return
    print("\nStudent Task Manager")
    for number, item in enumerate(tasks, start=1):
        status = "Completed" if item["completed"] else "Pending"
        print(f"{number}. {item['task']} [{status}]")

def mark_completed(number):
    if 1 <= number <= len(tasks):
        tasks[number - 1]["completed"] = True
        print("Task marked as completed.")
    else:
        print("Invalid task number.")

def main():
    while True:
        print("\n--- Student Task Manager ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task completed")
        print("4. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                add_task(task)
            else:
                print("Task cannot be empty.")
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_tasks()
            try:
                mark_completed(int(input("Enter task number: ")))
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
