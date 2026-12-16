"""CLI Task Manager (Program 1).

A menu-based application to add, view, search, update, delete,
categorize and count daily tasks. Tasks are kept in memory while
the program is running.
"""

# Tuples are used because these options never change.
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Global variables
tasks = []          # list of task dictionaries
next_task_id = 1    # ID that will be given to the next new task


def get_non_empty_input(prompt):
    """Keep asking until the user enters some text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: This field cannot be empty. Please try again.")


def choose_option(heading, options):
    """Show numbered options and return the one the user selects."""
    print(f"\n{heading}:")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")

    while True:
        choice = input(f"Enter choice (1-{len(options)}): ").strip()
        for number, option in enumerate(options, start=1):
            if choice == str(number):
                return option
        print("Error: Invalid selection. Please try again.")


def get_task_id(prompt):
    """Read a task ID. Return None if it is not a number."""
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("Error: Task ID must be a number.")
        return None


def find_task_by_id(task_id):
    """Return the task with the given ID, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def display_task(task):
    """Print the details of one task."""
    print("-" * 40)
    print(f"ID          : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")


def display_task_list(task_list):
    """Print every task in the given list."""
    for task in task_list:
        display_task(task)
    print("-" * 40)


def add_task():
    """Add a new task with a unique ID and Pending status."""
    global next_task_id  # we change the global counter here

    print("\n--- Add New Task ---")
    title = get_non_empty_input("Enter task title: ").title()
    description = get_non_empty_input("Enter task description: ")
    category = choose_option("Select a category", CATEGORIES)

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": STATUSES[0],
    }
    tasks.append(task)
    next_task_id += 1
    print(f"\nTask added successfully with ID {task['id']}.")


def display_all_tasks():
    """Show all tasks, or a message if there are none."""
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return
    display_task_list(tasks)


def search_task():
    """Search for a task by ID or by title."""
    print("\n--- Search Task ---")
    if not tasks:
        print("No tasks available to search.")
        return

    method = choose_option("Search by", ("Task ID", "Title"))
    matches = []

    if method == "Task ID":
        task_id = get_task_id("Enter task ID: ")
        if task_id is None:
            return
        task = find_task_by_id(task_id)
        if task:
            matches.append(task)
    else:
        keyword = get_non_empty_input("Enter title (full or part): ").lower()
        for task in tasks:
            if keyword in task["title"].lower():
                matches.append(task)

    if matches:
        print(f"\nFound {len(matches)} matching task(s):")
        display_task_list(matches)
    else:
        print("Task not found.")


def update_task_status():
    """Change the status of a task to Pending or Completed."""
    print("\n--- Update Task Status ---")
    if not tasks:
        print("No tasks available to update.")
        return

    task_id = get_task_id("Enter task ID: ")
    if task_id is None:
        return

    task = find_task_by_id(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    task["status"] = choose_option("Select new status", STATUSES)
    print(f"\nStatus of task {task_id} updated to {task['status']}.")


def delete_task():
    """Delete a task using its ID."""
    print("\n--- Delete Task ---")
    if not tasks:
        print("No tasks available to delete.")
        return

    task_id = get_task_id("Enter task ID: ")
    if task_id is None:
        return

    task = find_task_by_id(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    tasks.remove(task)
    print(f"Task {task_id} ('{task['title']}') deleted successfully.")


def display_tasks_by_category():
    """Show only the tasks of the selected category."""
    print("\n--- Tasks by Category ---")
    category = choose_option("Select a category", CATEGORIES)
    matches = [task for task in tasks if task["category"] == category]

    if not matches:
        print(f"No tasks found in the {category} category.")
        return

    print(f"\nTasks in {category}:")
    display_task_list(matches)


def count_tasks():
    """Show total, pending and completed task counts."""
    pending = 0
    completed = 0
    for task in tasks:
        if task["status"] == "Completed":
            completed += 1
        else:
            pending += 1

    print("\n--- Task Count ---")
    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {pending}")
    print(f"Completed tasks : {completed}")


def show_menu():
    """Print the main menu."""
    print("\n========== TASK MANAGER ==========")
    print("1. Add a New Task")
    print("2. Display All Tasks")
    print("3. Search for a Task")
    print("4. Update Task Status")
    print("5. Delete a Task")
    print("6. Display Tasks by Category")
    print("7. Count Tasks")
    print("8. Exit")
    print("==================================")


def main():
    """Run the menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Thank you for using Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
