def garden_operations(operation_number):
        print(f"Testing operation {operation_number}...")
        if (operation_number == 0):
            return (int("abc"))
        elif (operation_number == 1):
            return (5 / 0)
        elif (operation_number == 2):
            return (open("file.txt", "r"))
        elif (operation_number == 3):
            return ("abc" + 39)
        else:
            return (4 + 2)
            
def test_error_types() -> None:
    i = 0  
    while (i < 5):
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except ValueError as ve:
            print(f"Caught ValueError: "
                  f"invalid literal for int() with base 10: 'abc'")
        except ZeroDivisionError as zde:
            print("Caught ZeroDivisionError: division by zero")
        except FileNotFoundError as fnfe:
            print("Caught FileNotFoundError: [Errno 2] No such file or directory:"
                  "'/non/existent/file")
        except TypeError as te:
            print("Caught TypeError: can only concatenate str "
                  "(not ' int ') to str")
        i = i + 1

    print()
    print("All error types tested successfully!")
