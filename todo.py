import os

FILE_NAME = "tasks.txt"


def load_tasks():   #for load the tasks 
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return [line.strip() for line in file.readlines()]
    return []


def save_tasks(tasks):   #save the task to file
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):  #view the task in the list
    if not tasks:
        print("\nNo tasks available!")
    else:
        print("\n--- Your To-Do List ---")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def add_task(tasks):  #for adding the tasks
    task = input("Enter your task: ").strip()

    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")


def remove_task(tasks):   #removing the task from the list
    view_tasks(tasks)

    if tasks:
        try:
            task_no = int(input("\nEnter task number to remove: "))

            if 1 <= task_no <= len(tasks):
                removed = tasks.pop(task_no - 1)
                save_tasks(tasks)
                print(f"Task '{removed}' removed successfully!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid number!")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            save_tasks(tasks)
            print("Thank you for using To-Do List!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()