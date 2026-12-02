"""Unit 3 Prepare - Task 1: Calculate and display the area of a rectangle."""

import sys


def get_positive_float(prompt: str) -> float:
    """Prompt the user until a valid positive number is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

        if value <= 0:
            print("Please enter a number greater than zero.")
            continue

        return value


def calculate_rectangle_area(length: float, width: float) -> float:
    """Return the area of a rectangle given its length and width."""
    return length * width


def main() -> None:
    """Run the rectangle area calculator."""
    print("=== Rectangle Area Calculator ===")
    length = get_positive_float("Enter the length of the rectangle: ")
    width = get_positive_float("Enter the width of the rectangle: ")

    area = calculate_rectangle_area(length, width)
    print(f"Length: {length:g}, Width: {width:g}")
    print(f"The area of the rectangle is: {area:.2f}")

    if sys.stdin.isatty():
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
