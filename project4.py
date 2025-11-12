# Simple To-Do List Application
# It allows users to add, view, and delete tasks easily.
# Function to display the available menu options

def show_menu():
    print("\n------ TO-DO LIST ------")
    print("1. Show all tasks")
    print("2. Add a task")
    print("3. Delete a task")
    print("4. Exit")

# Function to show the list of tasks
def view_tasks(tasks):
    if len(tasks) == 0:
        print("\nNo tasks added yet.")
    else:
        print("\nYour Current Tasks:")
        # Display each task with its index number
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

# Function to add a new task
def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"Task '{task}' added successfully!")

# Function to remove a task by number
def remove_task(tasks):
    if len(tasks) == 0:
        print("\nThere are no tasks to remove.")
    else:
        view_tasks(tasks)
        try:
            num = int(input("Enter the task number to delete: "))
            removed = tasks.pop(num - 1)
            print(f"Task '{removed}' deleted successfully!")
        except (ValueError, IndexError):
            print("Invalid input! Please enter a correct number.")

# Main function to control the entire app
def main():
    tasks = []  # Empty list to hold all user tasks

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            remove_task(tasks)
        elif choice == '4':
            print("Thank you for using the To-Do List App. Goodbye!")
            break
        else:
            print("Please enter a valid option (1–4).")

# Program starts running from here
if __name__ == "__main__":
    main()
