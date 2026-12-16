"""Task Summary and Progress Analyzer (Program 2).

Collects task information from the user and prints a summary report.
This program works independently of task_manager.py.
"""

# Tuples are used because these options never change.
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Ask how many tasks to analyze (a whole number, 0 or more)."""
    while True:
        try:
            count = int(input("How many tasks do you want to analyze? ").strip())
        except ValueError:
            print("Error: Please enter a whole number.")
            continue

        if count < 0:
            print("Error: Number of tasks cannot be negative.")
            continue
        return count


def get_title():
    """Ask for a task title that is not empty."""
    while True:
        title = input("Enter task title: ").strip().title()
        if title:
            return title
        print("Error: Task title cannot be empty.")


def get_valid_option(prompt, options):
    """Accept only a value found in options (not case-sensitive)."""
    while True:
        value = input(f"{prompt} ({'/'.join(options)}): ").strip().title()
        if value in options:
            return value
        print(f"Error: Please enter one of: {', '.join(options)}.")


def collect_tasks(count):
    """Collect details of each task and return them as a list."""
    tasks = []
    for number in range(1, count + 1):
        print(f"\n--- Task {number} of {count} ---")
        task = {
            "title": get_title(),
            "category": get_valid_option("Enter category", CATEGORIES),
            "status": get_valid_option("Enter status", STATUSES),
        }
        tasks.append(task)
    return tasks


def filter_by_status(tasks, status):
    """Return the titles of the tasks that have the given status."""
    return [task["title"] for task in tasks if task["status"] == status]


def count_by_category(tasks):
    """Return a dictionary with the number of tasks in each category."""
    counts = {category: 0 for category in CATEGORIES}
    for task in tasks:
        counts[task["category"]] += 1
    return counts


def calculate_completion(completed, total):
    """Return the completion percentage (0 if there are no tasks)."""
    if total == 0:
        return 0.0
    return completed / total * 100


def print_titles(heading, titles):
    """Print a numbered list of task titles."""
    print(f"\n{heading}:")
    if not titles:
        print("  None")
        return
    for number, title in enumerate(titles, start=1):
        print(f"  {number}. {title}")


def generate_report(tasks):
    """Print the summary report."""
    total = len(tasks)
    completed = filter_by_status(tasks, "Completed")
    pending = filter_by_status(tasks, "Pending")
    percentage = calculate_completion(len(completed), total)

    print("\n========== TASK SUMMARY REPORT ==========")
    print(f"Total tasks           : {total}")
    print(f"Completed tasks       : {len(completed)}")
    print(f"Pending tasks         : {len(pending)}")
    print(f"Completion percentage : {percentage:.2f}%")

    print("\nTasks by category:")
    for category, number in count_by_category(tasks).items():
        print(f"  {category:<10}: {number}")

    print_titles("Pending tasks", pending)
    print_titles("Completed tasks", completed)
    print("=========================================")


def main():
    """Run the analyzer."""
    print("===== TASK SUMMARY AND PROGRESS ANALYZER =====")
    count = get_task_count()

    if count == 0:
        print("\nNo tasks to analyze.")

    tasks = collect_tasks(count)
    generate_report(tasks)


if __name__ == "__main__":
    main()
