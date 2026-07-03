#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    print(f"Testing operation {operation_number}...")
    if (operation_number == 0):
        int("abc")
    elif (operation_number == 1):
        5 / 0
    elif (operation_number == 2):
        open("file.txt", "r")
    elif (operation_number == 3):
        "abc" + 39
    else:
        4 + 2


def test_error_types() -> None:
    i = 0
    while (i < 5):
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        i = i + 1


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print()
    print("All error types tested successfully!")
