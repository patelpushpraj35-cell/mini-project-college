"""
Calculator with History - Python Mini Project

Commands:
    history : Display all saved calculations
    clear   : Clear the history file
    exit    : Exit the calculator

Calculations must be entered in the form: number operator number
Examples: 8 + 5, 12.5 * 4, -10 / 2
Supported operators: +, -, *, /
"""

from pathlib import Path

HISTORY_FILE = Path(__file__).with_name("history.txt")


def show_history():
    """Display saved calculations, or a message if history is empty."""
    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            lines = file.readlines()

        if not lines:
            print("No history found.")
            return

        print("\n--- Calculation History ---")
        for line in lines:
            print(line.rstrip())
        print("---------------------------")
    except FileNotFoundError:
        print("No history found.")


def clear_history():
    """Empty the history file, creating it if it does not exist."""
    with HISTORY_FILE.open("w", encoding="utf-8"):
        pass
    print("History cleared.")


def parse_calculation(user_input):
    """Parse 'number operator number' and return (left, operator, right)."""
    parts = user_input.split()

    if len(parts) != 3:
        raise ValueError("Enter the calculation in this format: 8 + 5")

    left_text, operator, right_text = parts

    if operator not in {"+", "-", "*", "/"}:
        raise ValueError("Supported operators are +, -, * and /.")

    try:
        left = float(left_text)
        right = float(right_text)
    except ValueError:
        raise ValueError("Please enter valid numbers.") from None

    return left, operator, right


def format_number(number):
    """Avoid displaying unnecessary .0 for whole-number results."""
    if number.is_integer():
        return str(int(number))
    return str(number)


def calculate(left, operator, right):
    """Perform the requested arithmetic operation."""
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        if right == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return left / right

    # The parser prevents this case, but keep the function safe on its own.
    raise ValueError("Invalid operator.")


def save_to_history(expression, result):
    """Append one calculation and its result to the history file."""
    with HISTORY_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{expression} = {result}\n")


def main():
    print("================================")
    print("     CALCULATOR WITH HISTORY")
    print("================================")
    print("Enter a calculation (example: 8 + 5)")
    print("Commands: history | clear | exit")

    while True:
        user_input = input("\nEnter calculation or command: ").strip()

        if not user_input:
            print("Please enter something.")
            continue

        command = user_input.lower()

        if command == "exit":
            print("Goodbye! Thank you for using the calculator.")
            break

        if command == "history":
            show_history()
            continue

        if command == "clear":
            clear_history()
            continue

        try:
            left, operator, right = parse_calculation(user_input)
            result = calculate(left, operator, right)

            left_text = format_number(left)
            right_text = format_number(right)
            result_text = format_number(result)
            expression = f"{left_text} {operator} {right_text}"

            print(f"Result: {result_text}")
            save_to_history(expression, result_text)

        except (ValueError, ZeroDivisionError) as error:
            print(f"Invalid input: {error}")
            continue


if __name__ == "__main__":
    main()
