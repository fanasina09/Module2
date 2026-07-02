#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        self.message = message

    def __str__(self) -> str:
        return self.message


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        self.message = message


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        self.message = message


def test_plant() -> None:
    raise PlantError("The tomato plant is wilting!")


def test_water() -> None:
    raise WaterError("Not enough water in the tank!")


def errors_test() -> None:
    print("Testing PlantError ...")
    try:
        test_plant()
    except PlantError as d:
        print(f"Caught PlantError: {d}")
    print()
    print("Testing WaterError ...")
    try:
        test_water()
    except WaterError as f:
        print(f"Caught WaterError: {f}")
    print()
    print('Testing catching all garden errors...')

    try:
        test_plant()
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    try:
        test_water()
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print()

    print('All custom error types work correctly!')


if __name__ == "__main__":
    print('=== Custom Garden Errors Demo ===')
    print()
    errors_test()
