"""Unit 3 Consolidate - Task 1: Calculate and display the area of a selected shape."""

import math
import sys
from typing import Callable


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


SHAPES: dict[str, tuple[str, tuple[str, ...], Callable[..., float]]] = {
    "1": ("Rectangle", ("Enter length: ", "Enter width: "), lambda length, width: length * width),
    "2": ("Square", ("Enter side length: ",), lambda side: side ** 2),
    "3": ("Triangle", ("Enter base: ", "Enter height: "), lambda base, height: 0.5 * base * height),
    "4": ("Circle", ("Enter radius: ",), lambda radius: math.pi * (radius ** 2)),
}


def main() -> None:
    """Prompt the user to choose a shape, enter dimensions, and display its area."""
    print("=== Shape Area Calculator ===")
    for key, (name, _, _) in SHAPES.items():
        print(f"{key}. {name}")

    choice = input("Select a shape (1-4): ").strip()
    while choice not in SHAPES:
        print("Invalid choice. Please select 1, 2, 3, or 4.")
        choice = input("Select a shape (1-4): ").strip()

    shape_name, prompts, formula = SHAPES[choice]
    dimensions = [get_positive_float(prompt) for prompt in prompts]
    area = formula(*dimensions)

    print(f"The area of the {shape_name.lower()} is: {area:.2f}")

    if sys.stdin.isatty():
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
