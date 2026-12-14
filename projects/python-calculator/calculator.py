"""Interactive four-function calculator with per-entry validation and recovery."""

import math
import re

AUTHOR = "Mitchell Cuvar"


def display_menu():
    """Show the calculator operations and the option to quit."""
    print("\nCalculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")


def read_number(prompt):
    """Prompt for an integer or a decimal until the entry is valid."""
    while True:
        entry = input(prompt).strip()

        # Allow an optional sign and decimal point, with at least one digit.
        if re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", entry):
            try:
                if "." not in entry:
                    return int(entry)
                number = float(entry)
                if math.isfinite(number):
                    return number
            except ValueError:
                # Python can reject integers that are too big.
                pass

        print("Invalid number. Enter an integer or a decimal and try again.")


def calculate(choice, first, second):
    """Apply the selected operation to the two numbers."""
    # Keep subtraction and division in the order the numbers were entered.
    if choice == "1":
        return first + second
    if choice == "2":
        return first - second
    if choice == "3":
        return first * second
    return first / second


def main():
    """Run the calculator menu until the user chooses to quit."""
    while True:
        display_menu()
        choice = input("Choose an option (1-5): ").strip()

        # Quit before asking for either number.
        if choice == "5":
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid option. Choose a number from 1 to 5.")
            continue

        # Validate each number separately so an invalid entry only repeats
        # the prompt for that number.
        first = read_number("Enter the first number: ")
        second = read_number("Enter the second number: ")

        # Catch syntax errors and return to the menu.
        try:
            result = calculate(choice, first, second)
            if isinstance(result, float) and not math.isfinite(result):
                raise OverflowError
            print(f"Result: {result}")
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")
        except (OverflowError, ValueError):
            print("Error: The result is too large to display.")

    print(f"This program was written by {AUTHOR}.")
    print("End of program.")


# Run the menu when this file is opened directly.
if __name__ == "__main__":
    main()
