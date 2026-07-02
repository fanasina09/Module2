#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int | None:
    try:
        converted = int(temp_str)
    except Exception:
        return None
    return converted


def test_temperature() -> None:

    valid_inp = '25'
    invalid_inp = 'abc'

    test1 = input_temperature(valid_inp)
    print(f"Input data is '{valid_inp}'")
    if test1 is not None:
        print(f"Temperature is now: {test1}°C")
    else:
        print(f"Caught input_temperature error: "
              f"invalid literal for int() with base 10: '{test1}'")

    print()

    test2 = input_temperature(invalid_inp)
    print(f"Input data is '{invalid_inp}'")
    if test2 is not None:
        print(f"Temperature is now: {test2}°C")
    else:
        print(f"Caught input_temperature error: "
              f"invalid literal for int() with base 10: '{invalid_inp}'")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
    print()
    print("All tests completed - program didn't crash!")
