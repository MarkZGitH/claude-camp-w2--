# To-Do List Manager
# A simple task tracker with JSON file persistence, plain-Python single file

# Import the json module to save/load data to a file
import json
# Import the os module to check if files exist
import os
# Import the datetime module to record timestamps and check overdue dates
from datetime import datetime


# Define the data file name (created in the same folder as this script)
DATA_FILE = "todos.json"

# Define allowed values for priority
ALLOWED_PRIORITIES = ["High", "Medium", "Low"]

# Define a sort weight for each priority (lower number = higher priority)
PRIORITY_WEIGHT = {"High": 1, "Medium": 2, "Low": 3}


# ---------- Data persistence with exception handling ----------

# Load all todos from the JSON file
# This is the core "exception handling in practice" point of this exercise
def load_todos():
    # Case 1: file does not exist yet (first-time run)
    # Return an empty list and continue silently - no error, no crash
    if not os.path.exists(DATA_FILE):
        return []

    # Case 2: file exists but might be corrupted or unreadable
    # Use try/except to catch any reading or parsing error
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Sanity check: the file should contain a list
        if not isinstance(data, list):
            raise ValueError("Data file is not a list")
        return data
    except (json.JSONDecodeError, ValueError) as e:
        # File is corrupted - back it up before resetting, never silently overwrite user data
        backup_name = DATA_FILE + ".broken"
        os.rename(DATA_FILE, backup_name)
        print("Warning: " + DATA_FILE + " was corrupted (" + str(e) + ")")
        print("The broken file has been backed up as " + backup_name)
        print("Starting with an empty to-do list.")
        return []
    except Exception as e:
        # Any other error (permissions, disk issues, etc.)
        print("Could not read " + DATA_FILE + ": " + str(e))
        print("Starting with an empty to-do list.")
        return []


# Save the todos list back to the JSON file
def save_todos(todos):
    # Wrap file writing in try/except to handle disk errors gracefully
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(todos, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print("Warning: could not save to file: " + str(e))


# ---------- ID generation (largest + 1, never reuse) ----------

# Generate the next todo ID based on the highest existing ID
def generate_next_id(todos):
    # If the list is empty, start from 1
    if len(todos) == 0:
        return 1
    # Find the largest existing ID
    max_id = 0
    for t in todos:
        if t["id"] > max_id:
            max_id = t["id"]
    return max_id + 1


# ---------- Validation helpers ----------

# Check if a date string matches the YYYY-MM-DD format
def validate_date(date_str):
    # An empty string is valid (due date is optional)
    if date_str == "":
        return True
    # Must be exactly 10 characters
    if len(date_str) != 10:
        return False
    # Positions 4 and 7 must be dashes
    if date_str[4] != "-" or date_str[7] != "-":
        return False
    # The other parts must be digits
    year = date_str[0:4]
    month = date_str[5:7]
    day = date_str[8:10]
    if year.isdigit() and month.isdigit() and day.isdigit():
        return True
    return False


# Helper to ask the user to pick from a list of allowed values
def ask_choice(prompt, allowed_list):
    print(prompt)
    for i in range(len(allowed_list)):
        print("  " + str(i + 1) + ". " + allowed_list[i])
    # Keep asking until a valid number is entered
    while True:
        choice = input("Enter number: ").strip()
        if choice.isdigit():
            index = int(choice) - 1
            if index >= 0 and index < len(allowed_list):
                return allowed_list[index]
        print("Invalid choice, please try again.")


# Return today's date as a YYYY-MM-DD string
def today_str():
    return datetime.now().strftime("%Y-%m-%d")


# Return the current timestamp as a readable string
def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ---------- Core operations ----------

# Add a new todo to the list
def add_todo(todos):
    print("\n--- Add New To-Do ---")

    # Ask for content (required field)
    content = input("Content: ").strip()
    if content == "":
        print("Content cannot be empty. Cancelled.")
        return

    # Ask for priority (with default Medium if user just presses Enter)
    print("Priority (press Enter for Medium):")
    print("  1. High")
    print("  2. Medium")
    print("  3. Low")
    priority_input = input("Enter number: ").strip()
    if priority_input == "":
        priority = "Medium"
    elif priority_input == "1":
        priority = "High"
    elif priority_input == "2":
        priority = "Medium"
    elif priority_input == "3":
        priority = "Low"
    else:
        print("Invalid choice. Cancelled.")
        return

    # Ask for due date (optional - empty input means no due date)
    due_date = input("Due date (YYYY-MM-DD, press Enter to skip): ").strip()
    if not validate_date(due_date):
        print("Invalid date format. Cancelled.")
        return

    # Build the new todo record
    new_todo = {
        "id": generate_next_id(todos),
        "content": content,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending",
        "created_at": now_str(),
        "completed_at": ""
    }

    # Add to the list and save to file
    todos.append(new_todo)
    save_todos(todos)
    print("Added as #" + str(new_todo["id"]) + ".")


# Mark a todo as done by its ID
def mark_done(todos):
    print("\n--- Mark Done ---")
    id_input = input("Enter todo ID to mark as done: ").strip()

    # Validate input is a number
    if not id_input.isdigit():
        print("Please enter a valid number.")
        return

    todo_id = int(id_input)
    # Find the todo with this ID
    found = None
    for t in todos:
        if t["id"] == todo_id:
            found = t
            break

    if found is None:
        print("To-do #" + str(todo_id) + " not found.")
        return

    # Check if it's already done
    if found["status"] == "Done":
        print("To-do #" + str(todo_id) + " is already marked as done.")
        return

    # Update status and record completion time
    found["status"] = "Done"
    found["completed_at"] = now_str()
    save_todos(todos)
    print("To-do #" + str(todo_id) + " marked as done.")


# Delete a todo permanently
def delete_todo(todos):
    print("\n--- Delete To-Do ---")
    id_input = input("Enter todo ID to delete: ").strip()

    if not id_input.isdigit():
        print("Please enter a valid number.")
        return

    todo_id = int(id_input)
    # Find the index of the todo with this ID
    found_index = -1
    for i in range(len(todos)):
        if todos[i]["id"] == todo_id:
            found_index = i
            break

    if found_index == -1:
        print("To-do #" + str(todo_id) + " not found.")
        return

    # Confirm before deleting
    content = todos[found_index]["content"]
    confirm = input("Delete \"" + content + "\"? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Cancelled.")
        return

    # Remove from list (note: the ID will not be reused for new todos)
    todos.pop(found_index)
    save_todos(todos)
    print("To-do #" + str(todo_id) + " deleted.")


# ---------- Sorting and display ----------

# Sort todos by priority (High > Medium > Low), then by due date (earliest first)
def sort_todos(todos):
    # Define a sort key function that returns a tuple
    # Python sorts tuples element by element, so priority is the primary sort key
    def sort_key(t):
        priority_rank = PRIORITY_WEIGHT.get(t["priority"], 99)
        # Todos with no due date are sorted last within the same priority
        due = t["due_date"] if t["due_date"] != "" else "9999-99-99"
        return (priority_rank, due)

    # Return a new sorted list (does not modify the original)
    return sorted(todos, key=sort_key)


# Print one todo row in a fixed-width table format
def print_todo_row(t):
    # Build status field, adding an overdue marker if applicable
    status = t["status"]
    if status == "Pending" and t["due_date"] != "" and t["due_date"] < today_str():
        status = "OVERDUE"

    # Pad each column to a fixed width for clean alignment
    id_str = ("#" + str(t["id"])).ljust(5)
    status_str = status.ljust(9)
    priority_str = t["priority"].ljust(8)
    due_str = (t["due_date"] if t["due_date"] != "" else "-").ljust(12)
    content = t["content"]

    print(id_str + " " + status_str + " " + priority_str + " " + due_str + " " + content)


# Print a table header that matches the row format
def print_table_header():
    print("ID    Status    Priority Due Date     Content")
    print("----- --------- -------- ------------ ----------------------")


# View todos with three filter modes
def view_todos(todos):
    print("\n--- View To-Dos ---")
    print("1. Pending only (default daily view)")
    print("2. Done only")
    print("3. All")
    choice = input("Choose option: ").strip()

    # If the underlying list is completely empty, give a friendly message
    if len(todos) == 0:
        print("No to-dos yet. Add your first one from the menu.")
        return

    # Filter according to the user's choice
    if choice == "1":
        filtered = [t for t in todos if t["status"] == "Pending"]
        label = "Pending"
    elif choice == "2":
        filtered = [t for t in todos if t["status"] == "Done"]
        label = "Done"
    elif choice == "3":
        filtered = todos
        label = "All"
    else:
        print("Invalid option.")
        return

    # Check the filtered result is not empty
    if len(filtered) == 0:
        print("No " + label.lower() + " to-dos found.")
        return

    # Sort and display
    sorted_list = sort_todos(filtered)
    print("")
    print("--- " + label + " (" + str(len(sorted_list)) + " items) ---")
    print_table_header()
    for t in sorted_list:
        print_todo_row(t)


# ---------- Main CLI loop ----------

# Main function: load data, show menu, dispatch operations
def main():
    # Load existing todos from the file at startup
    # If the file doesn't exist, this returns an empty list (no error)
    todos = load_todos()

    print("=== To-Do List Manager ===")
    # Show a brief startup summary so the user sees their state immediately
    pending_count = 0
    for t in todos:
        if t["status"] == "Pending":
            pending_count = pending_count + 1
    print("You have " + str(pending_count) + " pending to-do(s).")

    # Main menu loop
    while True:
        print("\n--- Menu ---")
        print("1. Add to-do")
        print("2. Mark as done")
        print("3. Delete to-do")
        print("4. View to-dos")
        print("0. Quit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            add_todo(todos)
        elif choice == "2":
            mark_done(todos)
        elif choice == "3":
            delete_todo(todos)
        elif choice == "4":
            view_todos(todos)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid option, please try again.")


# Standard Python entry point: only run main() when this file is executed directly
if __name__ == "__main__":
    main()