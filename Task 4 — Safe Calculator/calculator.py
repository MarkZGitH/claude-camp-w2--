# Safe Calculator
# A simple expression-mode calculator with friendly error handling
# Plain-Python single file, no third-party dependencies


# ---------- Constants ----------

# Map every supported operator alias to a canonical operator symbol
# This lets users type whichever symbol is easiest on their keyboard
OPERATOR_ALIASES = {
    "+": "+",
    "-": "-",
    "*": "*",
    "x": "*",
    "×": "*",
    "/": "/",
    "÷": "/"
}

# Commands that exit the program (any of these works)
QUIT_COMMANDS = {"quit", "exit", "q"}


# ---------- Result formatting ----------

# Format a numeric result for friendly display
# Examples: 8.0 -> "8", 14.285714285714 -> "14.285714", 1234567 -> "1,234,567"
def format_result(value):
    # If the value is effectively an integer, show it as an integer
    # (e.g. 5 + 3 should show "8", not "8.0")
    if value == int(value):
        # Format with thousand separators for readability on large numbers
        return "{:,}".format(int(value))

    # For floats, limit to 6 decimal places and strip trailing zeros
    # Format the number with 6 decimal places first
    text = "{:,.6f}".format(value)

    # Remove unnecessary trailing zeros after the decimal point
    # Example: "14.285710" -> "14.28571", "8.500000" -> "8.5"
    if "." in text:
        text = text.rstrip("0")
        # If we stripped everything after the dot, remove the dot too
        if text.endswith("."):
            text = text[:-1]

    return text


# ---------- Expression parsing ----------

# Parse a user input line into (left_number, operator, right_number)
# Returns None if the input is not a valid expression
# Raises ValueError with a friendly message if there's a specific problem to report
def parse_expression(line, last_answer):
    # Split the input by whitespace
    parts = line.split()

    # An expression must have exactly 3 parts: number operator number
    if len(parts) != 3:
        raise ValueError("Incomplete expression. Try: 5 + 3")

    left_str = parts[0]
    op_str = parts[1]
    right_str = parts[2]

    # Resolve 'ans' to the last answer (case-insensitive)
    # Users can use 'ans' on either side: "ans + 5" or "5 + ans"
    if left_str.lower() == "ans":
        if last_answer is None:
            raise ValueError("No previous result yet. Run a calculation first.")
        left = last_answer
    else:
        # Try to convert to a number
        try:
            left = float(left_str)
        except ValueError:
            raise ValueError("Invalid number '" + left_str + "'")

    # Same logic for the right operand
    if right_str.lower() == "ans":
        if last_answer is None:
            raise ValueError("No previous result yet. Run a calculation first.")
        right = last_answer
    else:
        try:
            right = float(right_str)
        except ValueError:
            raise ValueError("Invalid number '" + right_str + "'")

    # Look up the operator in the alias table
    # Use lowercase for the 'x' alias to be case-insensitive
    op_key = op_str.lower()
    if op_key not in OPERATOR_ALIASES:
        raise ValueError("Unsupported operator '" + op_str + "'. Try + - * /")

    operator = OPERATOR_ALIASES[op_key]

    return (left, operator, right)


# ---------- Core calculation ----------

# Perform the actual calculation with division-by-zero protection
def calculate(left, operator, right):
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        # Guard against division by zero
        if right == 0:
            raise ValueError("Cannot divide by zero")
        return left / right
    # This should never happen because parse_expression already validates
    raise ValueError("Unknown operator")


# ---------- Display helpers ----------

# Print the welcome banner shown once at startup
def show_welcome():
    print("=== Safe Calculator ===")
    print("")
    print("Usage:")
    print("  Type an expression like:  12 + 5")
    print("  Operators: + - * /  (also × ÷ x)")
    print("  Use 'ans' for the last result:  ans * 1.1")
    print("")
    print("Commands:")
    print("  history   show calculation history")
    print("  clear     clear history")
    print("  help      show full help")
    print("  quit      exit")
    print("")


# Print detailed help (triggered by the 'help' command)
def show_help():
    print("")
    print("--- Full Help ---")
    print("")
    print("Basic calculations:")
    print("  5 + 3        addition")
    print("  10 - 4       subtraction")
    print("  6 * 7        multiplication (also: 6 x 7, 6 × 7)")
    print("  20 / 4       division (also: 20 ÷ 4)")
    print("")
    print("Use the last answer with 'ans':")
    print("  100 + 50     -> 150")
    print("  ans * 0.1    -> 15.0")
    print("  ans + 5      -> 20.0")
    print("")
    print("Commands:")
    print("  history      list all calculations from this session")
    print("  clear        clear the history")
    print("  help         show this help")
    print("  quit / exit / q   leave the calculator")
    print("")
    print("Notes:")
    print("  - Integers display without decimals: 5 + 3 = 8")
    print("  - Decimals show up to 6 places: 10 / 3 = 3.333333")
    print("  - Large numbers use thousand separators: 1,234,567")
    print("  - Press Ctrl+C any time to exit safely")
    print("")


# Show the list of calculations done in this session
def show_history(history):
    if len(history) == 0:
        print("No calculations yet.")
        return

    print("")
    print("--- History (" + str(len(history)) + " items) ---")
    # Loop through history with an index starting at 1
    for i in range(len(history)):
        print(str(i + 1) + ". " + history[i])
    print("")


# ---------- Main loop ----------

def main():
    # Show the welcome banner once at startup
    show_welcome()

    # Initialize state: history list and last answer (None until first calculation)
    history = []
    last_answer = None

    # Wrap the main loop in try/except to catch Ctrl+C globally
    # This lets the user exit gracefully even mid-input
    try:
        while True:
            # Get user input with the > prompt (no extra space after >)
            line = input("> ").strip()

            # Empty input: silently ignore and wait for the next line
            if line == "":
                continue

            # Convert to lowercase for command matching (but keep original for parsing)
            command = line.lower()

            # Handle quit commands
            if command in QUIT_COMMANDS:
                print("Goodbye.")
                break

            # Handle history command
            if command == "history":
                show_history(history)
                continue

            # Handle clear command
            if command == "clear":
                history = []
                print("History cleared.")
                continue

            # Handle help command
            if command == "help":
                show_help()
                continue

            # Otherwise, try to parse and calculate the expression
            # Wrap in try/except so any error is caught and shown nicely
            try:
                # Parse the expression into three parts
                left, operator, right = parse_expression(line, last_answer)

                # Perform the calculation
                result = calculate(left, operator, right)

                # Format the result for display
                formatted = format_result(result)

                # Print the result on its own line
                print(formatted)

                # Save the result for use with 'ans' next time
                last_answer = result

                # Add this calculation to the history (using the original line for clarity)
                history.append(line + " = " + formatted)

            except ValueError as e:
                # ValueError is raised by parse_expression and calculate
                # for all expected errors (bad input, divide by zero, etc.)
                print("Error: " + str(e))

            except Exception as e:
                # Catch-all for any unexpected error, so the program never crashes
                print("Unexpected error: " + str(e))

    except KeyboardInterrupt:
        # User pressed Ctrl+C - exit gracefully with a newline for tidy output
        print("")
        print("Goodbye.")
    except EOFError:
        # User pressed Ctrl+D (end of input) - also exit gracefully
        print("")
        print("Goodbye.")


# Standard Python entry point: only run main() when this file is executed directly
if __name__ == "__main__":
    main()