# Employee Roster Manager for Australian HR
# Simple single-file version

# Import the json module to save/load data to a file
import json
# Import the os module to check if the data file exists
import os

# Define the data file name (will be created in the same folder as this script)
DATA_FILE = "employees.json"

# Define allowed values for some fields (used in validation)
ALLOWED_GENDERS = ["Male", "Female", "Other", "Prefer not to say"]
ALLOWED_EMPLOYMENT_TYPES = ["Full-time", "Part-time", "Casual"]
ALLOWED_VISA_STATUS = ["Citizen", "PR", "Work Visa"]


# ---------- Data persistence ----------

# Load all employees from the JSON file into a dictionary
def load_data():
    # If the file does not exist yet, return an empty dictionary
    if not os.path.exists(DATA_FILE):
        return {}
    # Open the file and read the JSON content
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# Save the employees dictionary back to the JSON file
def save_data(employees):
    # Open the file in write mode and dump the dictionary as JSON
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        # indent=2 makes the file human-readable
        json.dump(employees, f, indent=2, ensure_ascii=False)


# ---------- ID generation ----------

# Generate the next employee ID based on the highest existing ID
def generate_next_id(employees):
    # If there are no employees yet, start from EMP001
    if len(employees) == 0:
        return "EMP001"
    # Collect the numeric part of every existing ID into a list
    numbers = []
    for emp_id in employees.keys():
        # Remove the "EMP" prefix and convert the rest to an integer
        number_part = int(emp_id[3:])
        numbers.append(number_part)
    # Find the largest number and add 1
    next_number = max(numbers) + 1
    # Format with leading zeros, e.g. 7 becomes "007"
    return "EMP" + str(next_number).zfill(3)


# ---------- Validation helpers ----------

# Check if the email looks valid (very basic check)
def validate_email(email):
    # Must contain "@" and "." to be considered valid
    if "@" in email and "." in email:
        return True
    return False


# Check if the date is in YYYY-MM-DD format
def validate_date(date_str):
    # The string must be exactly 10 characters long
    if len(date_str) != 10:
        return False
    # Positions 4 and 7 must be dashes
    if date_str[4] != "-" or date_str[7] != "-":
        return False
    # The other characters must be digits
    year = date_str[0:4]
    month = date_str[5:7]
    day = date_str[8:10]
    if year.isdigit() and month.isdigit() and day.isdigit():
        return True
    return False


# Check if a value is in a given allowed list
def validate_choice(value, allowed_list):
    if value in allowed_list:
        return True
    return False


# Helper to ask the user to pick from a list of allowed values
def ask_choice(prompt, allowed_list):
    # Show the prompt and the list of allowed options
    print(prompt)
    for i in range(len(allowed_list)):
        print("  " + str(i + 1) + ". " + allowed_list[i])
    # Keep asking until the user enters a valid number
    while True:
        choice = input("Enter number: ").strip()
        if choice.isdigit():
            index = int(choice) - 1
            if index >= 0 and index < len(allowed_list):
                return allowed_list[index]
        print("Invalid choice, please try again.")


# ---------- Core operations ----------

# Add a new employee to the roster
def add_employee(employees):
    print("\n--- Add New Employee ---")

    # Ask for first name (cannot be empty)
    first_name = input("First name: ").strip()
    if first_name == "":
        print("First name cannot be empty. Cancelled.")
        return

    # Ask for surname (cannot be empty)
    surname = input("Surname: ").strip()
    if surname == "":
        print("Surname cannot be empty. Cancelled.")
        return

    # Ask for gender using the choice helper
    gender = ask_choice("Gender:", ALLOWED_GENDERS)

    # Ask for email and validate the format
    email = input("Email: ").strip()
    if not validate_email(email):
        print("Invalid email format. Cancelled.")
        return

    # Ask for employment type using the choice helper
    employment_type = ask_choice("Employment type:", ALLOWED_EMPLOYMENT_TYPES)

    # Ask for start date and validate the format
    start_date = input("Start date (YYYY-MM-DD): ").strip()
    if not validate_date(start_date):
        print("Invalid date format. Cancelled.")
        return

    # Ask for position
    position = input("Position: ").strip()
    if position == "":
        print("Position cannot be empty. Cancelled.")
        return

    # Ask for visa status using the choice helper
    visa_status = ask_choice("Visa status:", ALLOWED_VISA_STATUS)

    # Generate the next available employee ID
    new_id = generate_next_id(employees)

    # Build the employee record as a dictionary
    new_employee = {
        "first_name": first_name,
        "surname": surname,
        "gender": gender,
        "email": email,
        "employment_type": employment_type,
        "start_date": start_date,
        "position": position,
        "visa_status": visa_status,
        "status": "Active"
    }

    # Add the new record to the main employees dictionary
    employees[new_id] = new_employee

    # Save the updated data to the file
    save_data(employees)

    print("Employee added successfully. ID: " + new_id)


# Print a single employee in a readable format
def print_employee(emp_id, emp):
    full_name = emp["first_name"] + " " + emp["surname"]
    print(emp_id + " | " + full_name + " | " + emp["gender"]
          + " | " + emp["employment_type"] + " | " + emp["position"]
          + " | Visa: " + emp["visa_status"] + " | " + emp["status"])


# View employees: either all, only active, or one by ID
def view_employee(employees):
    print("\n--- View Employees ---")
    print("1. View all (including terminated)")
    print("2. View active only")
    print("3. View one by ID")
    choice = input("Choose option: ").strip()

    # Option 1: show all employees
    if choice == "1":
        if len(employees) == 0:
            print("No employees in the roster.")
            return
        for emp_id in employees:
            print_employee(emp_id, employees[emp_id])

    # Option 2: show only active employees
    elif choice == "2":
        found = False
        for emp_id in employees:
            if employees[emp_id]["status"] == "Active":
                print_employee(emp_id, employees[emp_id])
                found = True
        if not found:
            print("No active employees.")

    # Option 3: look up by exact employee ID
    elif choice == "3":
        emp_id = input("Enter employee ID (e.g. EMP001): ").strip().upper()
        if emp_id in employees:
            # Print all details for this employee
            emp = employees[emp_id]
            print("ID:              " + emp_id)
            print("First name:      " + emp["first_name"])
            print("Surname:         " + emp["surname"])
            print("Gender:          " + emp["gender"])
            print("Email:           " + emp["email"])
            print("Employment type: " + emp["employment_type"])
            print("Start date:      " + emp["start_date"])
            print("Position:        " + emp["position"])
            print("Visa status:     " + emp["visa_status"])
            print("Status:          " + emp["status"])
        else:
            print("Employee ID not found.")
    else:
        print("Invalid option.")


# Search employees by first name or surname (case-insensitive partial match)
def search_employee(employees):
    print("\n--- Search Employees ---")
    keyword = input("Enter name keyword: ").strip().lower()
    if keyword == "":
        print("Keyword cannot be empty.")
        return

    # Loop through all employees and check both name fields
    found = False
    for emp_id in employees:
        emp = employees[emp_id]
        first_lower = emp["first_name"].lower()
        surname_lower = emp["surname"].lower()
        # Match if the keyword appears in either field
        if keyword in first_lower or keyword in surname_lower:
            print_employee(emp_id, emp)
            found = True

    if not found:
        print("No matching employees found.")


# Update one field of an existing employee
def update_employee(employees):
    print("\n--- Update Employee ---")
    emp_id = input("Enter employee ID to update: ").strip().upper()

    # Check the ID exists before doing anything
    if emp_id not in employees:
        print("Employee ID not found.")
        return

    emp = employees[emp_id]
    # Show the user which fields can be updated
    print("Which field do you want to update?")
    print("1. First name")
    print("2. Surname")
    print("3. Gender")
    print("4. Email")
    print("5. Employment type")
    print("6. Position")
    print("7. Visa status")
    choice = input("Choose option: ").strip()

    # Update the chosen field after validating the new value
    if choice == "1":
        new_value = input("New first name: ").strip()
        if new_value == "":
            print("Value cannot be empty. Cancelled.")
            return
        emp["first_name"] = new_value
    elif choice == "2":
        new_value = input("New surname: ").strip()
        if new_value == "":
            print("Value cannot be empty. Cancelled.")
            return
        emp["surname"] = new_value
    elif choice == "3":
        emp["gender"] = ask_choice("New gender:", ALLOWED_GENDERS)
    elif choice == "4":
        new_value = input("New email: ").strip()
        if not validate_email(new_value):
            print("Invalid email format. Cancelled.")
            return
        emp["email"] = new_value
    elif choice == "5":
        emp["employment_type"] = ask_choice("New employment type:", ALLOWED_EMPLOYMENT_TYPES)
    elif choice == "6":
        new_value = input("New position: ").strip()
        if new_value == "":
            print("Value cannot be empty. Cancelled.")
            return
        emp["position"] = new_value
    elif choice == "7":
        emp["visa_status"] = ask_choice("New visa status:", ALLOWED_VISA_STATUS)
    else:
        print("Invalid option.")
        return

    # Save the updated dictionary back to the file
    save_data(employees)
    print("Employee updated successfully.")


# Terminate an employee (soft delete: change status, keep the record)
def terminate_employee(employees):
    print("\n--- Terminate Employee ---")
    emp_id = input("Enter employee ID to terminate: ").strip().upper()

    # Make sure the employee exists
    if emp_id not in employees:
        print("Employee ID not found.")
        return

    # Make sure the employee is not already terminated
    if employees[emp_id]["status"] == "Terminated":
        print("This employee is already terminated.")
        return

    # Ask for confirmation before changing the status
    full_name = employees[emp_id]["first_name"] + " " + employees[emp_id]["surname"]
    confirm = input("Confirm terminating " + full_name + "? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Cancelled.")
        return

    # Soft delete: only change the status field, keep all other data
    employees[emp_id]["status"] = "Terminated"
    save_data(employees)
    print("Employee terminated. Record kept for compliance (Fair Work: 7-year retention).")


# ---------- Main CLI loop ----------

# Main function: shows the menu and dispatches to the chosen operation
def main():
    # Load existing data from the file at startup
    employees = load_data()

    print("=== Employee Roster Manager ===")

    # Keep looping until the user chooses to quit
    while True:
        print("\n--- Menu ---")
        print("1. Add employee")
        print("2. View employees")
        print("3. Search employees")
        print("4. Update employee")
        print("5. Terminate employee")
        print("0. Quit")

        choice = input("Choose option: ").strip()

        # Dispatch based on user input
        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            view_employee(employees)
        elif choice == "3":
            search_employee(employees)
        elif choice == "4":
            update_employee(employees)
        elif choice == "5":
            terminate_employee(employees)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid option, please try again.")


# Standard Python entry point: only run main() when this file is executed directly
if __name__ == "__main__":
    main()