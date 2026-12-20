<p align="center">
  <img src="banner.svg" alt="Python CLI Task Manager banner" width="100%">
</p>
<p align="center">
  <a href="https://muazzam7-coder.github.io/python-cli-task-manager/">
    <img src="https://img.shields.io/badge/Live%20Preview-Open%20Website-7057e8?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Live Preview">
  </a>
</p>
# Python CLI Task Manager

## Project Title and Overview

**Project name:** Python CLI Task Manager

**Purpose:** To help users organize and manage their daily tasks from the command line.

The CLI Task Manager lets you add, view, search, update and delete tasks, organize them by category and check your progress. The project has two separate, independent Python programs. Only Python 3 is needed; no external libraries are used.

```
python-cli-task-manager/
|-- task_manager.py
|-- task_summary_analyzer.py
|-- banner.svg
|-- program1_flow.svg
|-- program2_flow.svg
`-- README.md
```

## Description of Both Programs

### Program 1: `task_manager.py`

An interactive, menu-based application.

1. **Add a New Task**: title, description and category (Study, Work, Personal, Health). Each task gets a unique ID and starts as `Pending`. Empty title or description is not allowed.
2. **Display All Tasks**: shows ID, title, description, category and status.
3. **Search for a Task**: by ID, or by full or partial title (not case-sensitive).
4. **Update Task Status**: `Pending` or `Completed`, with ID and status validation.
5. **Delete a Task**: by ID, with a confirmation message.
6. **Display Tasks by Category**.
7. **Count Tasks**: total, pending and completed.
8. **Exit**: the menu repeats until this is chosen. Invalid choices do not crash the program.

Tasks are stored in memory, so they are cleared when the program closes.

<p align="center">
  <img src="program1_flow.svg" alt="Program 1 menu flow" width="100%">
</p>

### Program 2: `task_summary_analyzer.py`

Asks how many tasks to analyze, collects the title, category and status of each, and prints a report with:

- Total, completed and pending tasks
- Number of tasks in each category
- Completion percentage
- List of pending tasks and list of completed tasks

It validates empty titles, categories, statuses and the number of tasks, and handles zero tasks. It collects its own data and does not depend on Program 1.

<p align="center">
  <img src="program2_flow.svg" alt="Program 2 analysis flow" width="100%">
</p>

## Python Concepts Used

| Concept | How it is applied |
|---|---|
| Variables and data types | Strings, integers, floats, lists, tuples and dictionaries hold task data |
| `input()` and `print()` | Reading user input and showing results |
| `if`, `elif`, `else` | Menu selection and validation |
| `for` and `while` loops | `while` repeats the menu and input prompts; `for` goes through tasks |
| Functions and parameters | Each feature has its own function, e.g. `find_task_by_id(task_id)` |
| Return values | Functions return tasks, lists, counts and percentages |
| Local and global scope | `tasks` and `next_task_id` are global; `global` is used to update the ID counter |
| String methods | `.strip()` removes extra spaces, `.title()` formats text, `.lower()` helps searching |
| List operations | `.append()` adds a task, `.remove()` deletes it, `len()` counts tasks |
| Tuples | `CATEGORIES` and `STATUSES` are fixed options |
| Searching and filtering | Search by ID or title, filter by category or status |
| Validation and error handling | Loops reject bad input; `try`/`except ValueError` handles non-numbers |
| f-strings | Formatted output, e.g. `f"{percentage:.2f}%"` |

## How to Run Both Programs

1. Install Python 3 (check with `python --version`).
2. Clone or download this repository and open a terminal in its folder.
3. Run each program separately:

```bash
python task_manager.py
```

```bash
python task_summary_analyzer.py
```

On macOS or Linux, use `python3` instead of `python`.

## Sample Input and Output

### Program 1

```text
========== TASK MANAGER ==========
1. Add a New Task
2. Display All Tasks
3. Search for a Task
4. Update Task Status
5. Delete a Task
6. Display Tasks by Category
7. Count Tasks
8. Exit
==================================
Enter your choice (1-8): 1

--- Add New Task ---
Enter task title: study python
Enter task description: Practice loops and functions

Select a category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter choice (1-4): 1

Task added successfully with ID 1.

... (menu shown again) ...

Enter your choice (1-8): 2

--- All Tasks ---
----------------------------------------
ID          : 1
Title       : Study Python
Description : Practice loops and functions
Category    : Study
Status      : Pending
----------------------------------------

... (menu shown again) ...

Enter your choice (1-8): 4

--- Update Task Status ---
Enter task ID: 1

Select new status:
  1. Pending
  2. Completed
Enter choice (1-2): 2

Status of task 1 updated to Completed.

... (menu shown again) ...

Enter your choice (1-8): 7

--- Task Count ---
Total tasks     : 1
Pending tasks   : 0
Completed tasks : 1

... (menu shown again) ...

Enter your choice (1-8): 8
Thank you for using Task Manager. Goodbye!
```

### Program 2

```text
===== TASK SUMMARY AND PROGRESS ANALYZER =====
How many tasks do you want to analyze? 3

--- Task 1 of 3 ---
Enter task title: python assignment
Enter category (Study/Work/Personal/Health): Study
Enter status (Pending/Completed): Completed

--- Task 2 of 3 ---
Enter task title: team meeting
Enter category (Study/Work/Personal/Health): Work
Enter status (Pending/Completed): Pending

--- Task 3 of 3 ---
Enter task title: morning walk
Enter category (Study/Work/Personal/Health): Health
Enter status (Pending/Completed): Completed

========== TASK SUMMARY REPORT ==========
Total tasks           : 3
Completed tasks       : 2
Pending tasks         : 1
Completion percentage : 66.67%

Tasks by category:
  Study     : 1
  Work      : 1
  Personal  : 0
  Health    : 1

Pending tasks:
  1. Team Meeting

Completed tasks:
  1. Python Assignment
  2. Morning Walk
=========================================
```

## Unit Cases & Test Cases with Test Results

The tests below were executed with Python 3 by supplying the listed inputs to the programs. Unit cases call individual functions directly.

### Unit Cases

#### Program 1: `task_manager.py`

| ID | Function | Case Type | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| U01 | `find_task_by_id` | Valid | ID `1` (exists) | `Task 1` | `Task 1` | Pass |
| U02 | `find_task_by_id` | Invalid | ID `9` (missing) | `None` | `None` | Pass |
| U03 | `get_task_id` | Valid | ` 5 ` | `5` | `5` | Pass |
| U04 | `get_task_id` | Invalid | `abc` | `None` | `None` | Pass |
| U05 | `get_non_empty_input` | Boundary | spaces, then `Read` | `Read` | `Read` | Pass |
| U06 | `choose_option` | Boundary | `0`, `5`, then `4` | `Health` | `Health` | Pass |

#### Program 2: `task_summary_analyzer.py`

| ID | Function | Case Type | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|---|
| U07 | `get_task_count` | Boundary | `0` | `0` | `0` | Pass |
| U08 | `get_task_count` | Invalid | `-1`, `x`, then `2` | `2` | `2` | Pass |
| U09 | `get_title` | Invalid | empty, then `gym` | `Gym` | `Gym` | Pass |
| U10 | `get_valid_option` | Valid | ` work ` | `Work` | `Work` | Pass |
| U11 | `get_valid_option` | Invalid | `Done`, then `pending` | `Pending` | `Pending` | Pass |
| U12 | `calculate_completion` | Boundary | `(0, 0)` | `0.0` | `0.0` | Pass |
| U13 | `calculate_completion` | Valid | `(1, 2)` | `50.0` | `50.0` | Pass |
| U14 | `calculate_completion` | Boundary | `(4, 4)` | `100.0` | `100.0` | Pass |
| U15 | `filter_by_status` | Valid | A Completed, B Pending; `Pending` | `['B']` | `['B']` | Pass |
| U16 | `count_by_category` | Valid | 2 Study tasks | `{'Study': 2, 'Work': 0, 'Personal': 0, 'Health': 0}` | `{'Study': 2, 'Work': 0, 'Personal': 0, 'Health': 0}` | Pass |
| U17 | `count_by_category` | Boundary | empty list | `{'Study': 0, 'Work': 0, 'Personal': 0, 'Health': 0}` | `{'Study': 0, 'Work': 0, 'Personal': 0, 'Health': 0}` | Pass |

### Program 1 Test Cases

| ID | Test Scenario | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| T01 | Add a valid task (valid) | Title `study python`, description, category `1`; view all | Task saved with ID 1, status Pending | `added successfully with ID 1`; shown as `Study Python`, `Pending` | Pass |
| T02 | Empty title / description (invalid) | Blank or only spaces, then valid text | Error and ask again | `This field cannot be empty` shown; task added after valid input | Pass |
| T03 | Invalid category (invalid) | `7`, `abc`, then `2` | Error and ask again | `Invalid selection` shown; task added after `2` | Pass |
| T04 | View empty task list (boundary) | Menu `2` | "No tasks" message | `No tasks available.` | Pass |
| T05 | Search existing task (valid) | ID `1`; title `PYTH` | Matching task shown | `Found 1 matching task(s)` for both searches | Pass |
| T06 | Search non-existing task (invalid) | ID `99`; title `zzz` | Not found message | `Task not found.` | Pass |
| T07 | Update status to Completed (valid) | ID `1`, status `2`; count | Status changes | `updated to Completed`; `Completed tasks : 1` | Pass |
| T08 | Invalid update input (invalid) | ID `99`; ID `abc`; status `5` | Error messages, no crash | `ID 99 not found`, `must be a number`, `Invalid selection` | Pass |
| T09 | Delete a task (valid) | ID `1`; view all | Confirmation, task removed | `deleted successfully`; `No tasks available.` | Pass |
| T10 | Delete invalid ID (invalid) | ID `50`; ID `x` | Error messages | `ID 50 not found`, `must be a number` | Pass |
| T11 | IDs stay unique after delete (boundary) | Add 2, delete ID 1, add 1 | New task gets ID 3 | New task got `ID 3` | Pass |
| T12 | Display by category (valid and empty) | Category `1`; category `2` | Only that category, or a message | Study task shown; `No tasks found in the Work category` | Pass |
| T13 | Count with zero tasks (boundary) | Menu `7` | All counts are 0 | `Total tasks : 0` | Pass |
| T14 | Invalid menu option (invalid) | `9`, `0`, `abc`, blank | Error, menu shown again | `Invalid menu choice` shown, no crash | Pass |
| T15 | Exit application (valid) | Menu `8` | Program closes | `Goodbye!` and program ended | Pass |

### Program 2 Test Cases

| ID | Test Scenario | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| A01 | Multiple valid tasks (valid) | 2 tasks, one Completed | Correct report | Total 2, completion 50.00% | Pass |
| A02 | Zero tasks (boundary) | `0` | Message and empty report, no error | `No tasks to analyze.`, total 0, 0.00% | Pass |
| A03 | Empty task title (invalid) | Blank, spaces, then `Read` | Error and ask again | `Task title cannot be empty.` | Pass |
| A04 | Invalid category / status (invalid) | `Sports`, `Done` | Error and ask again | Allowed values listed; valid values accepted | Pass |
| A05 | All completed (boundary) | 2 Completed tasks | 100% completion | `100.00%` | Pass |
| A06 | All pending (boundary) | 2 Pending tasks | 0% completion | `0.00%` | Pass |
| A07 | Mixed statuses (valid) | 1 Completed, 2 Pending | 33.33%, 2 pending | `33.33%`, `Pending tasks : 2` | Pass |
| A08 | Same category repeated (valid) | 3 Work tasks (`Work`, `work`) | Work count is 3 | `Work : 3` | Pass |
| A09 | Invalid number of tasks (invalid) | `abc`, `-2`, `2.5`, then `1` | Error and ask again | `whole number` / `cannot be negative` errors | Pass |

## Author Details

- **GitHub Username:** Muazzam7-coder
- **GitHub Repository URL:** https://github.com/Muazzam7-coder/python-cli-task-manager
- **Email Address:** muazzamshabber.devloper@gmail.com
