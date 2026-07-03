#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int | None:
    try:
        converted = int(temp_str)
        if (converted >= 0 and converted <= 40):
            return converted
        elif (converted > 40):
            raise ValueError(f"Caught input_temperature error:"
                  f"{converted} is too hot for plants (max 40°C)")
        elif (converted < 0):
            raise ValueError(f"Caught input_temperature error: "
                             f"{converted} is too cold for plants (min 0°C)")
    except ValueError as e:
        raise e
    return None


def test_temperature() -> None:
    inputs = ['25', 'abc', '45', '-5']
    for inp in inputs:
        try:
            print(f"Input data is '{inp}'")
            result = input_temperature(inp)
            if result is not None:
                print(f"Temperature is now {result}°C")
                print()
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
            print()


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()
    print()
    print("All tests completed - program didn't crash")
