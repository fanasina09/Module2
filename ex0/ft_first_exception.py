#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    converted = int(temp_str)
    return converted


def test_temperature() -> None:

    inputs = ['25', 'abc']
    for input in inputs:
        print(f"Input data is '{input}'")
        try:
            test = input_temperature(input)
            print(f"Temperature is now: {test}°C")
        except Exception as e:
            print(f"Caught input_temperature error: "
                  f"{e}")
        print()


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
    print()
    print("All tests completed - program didn't crash!")
