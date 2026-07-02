#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int | None:
    try:
        converted = int(temp_str)
        if (converted >= 0 and converted <= 40):
            return converted
        elif (converted > 40):
            print(f"Caught input_temperature error:"
                  f"{converted} is too hot for plants (max 40°C)")
        elif (converted < 0):
            print(f"Caught input_temperature error: "
                  f"{converted} is too cold for plants (min 0°C)")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    return None


def test_temperature() -> None:
    valid_inp = '25'
    invalid_inp = 'abc'
    above_max = '45'
    under_min = '-5'
    print(f"Input data is '{valid_inp}'")
    test1 = input_temperature(valid_inp)
    if test1 is not None:
        print(f'Temperature is now {test1}°C')
    else:
        print(f"Caught input_temperature error: invalid literal for int()"
              f" with base 10: '{invalid_inp}'")
    test2 = input_temperature(invalid_inp)
    if test2 is not None:
        print(f'Temperature is now {test2}°C')
    else:
        print(f"Caught input_temperature error: invalid literal for int()"
              f" with base 10: '{invalid_inp}'")
    test3 = input_temperature(above_max)
    print(f"Input data is '{above_max}'")
    if test3 is not None:
        print(f'Temperature is now {test3}°C')
    else:
        print(f"Caught input_temperature error: {above_max} is too"
              f" hot for plants (max 40°C)")
    test4 = input_temperature(under_min)
    print(f"Input data is '{under_min}'")
    if test4 is not None:
        print(f'Temperature is now {test4}°C')
    else:
        print(f"Caught input_temperature error: {under_min} is too"
              f" cold for plants (min 0°C)")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()
