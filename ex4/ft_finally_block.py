#!/usr/bin/env python3

class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        self.message = message

    def __str__(self) -> str:
        return self.message


def water_plant(plant_name: str) -> str:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Caught PlantError: Invalid plant name to water: "
                         f"'{plant_name}'")
    else:
        print(f"Watering {plant_name}: [OK]")
    return plant_name


def test_watering_system() -> None:
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrots")
    except PlantError as e:
        print(e)
        print("...ending tests and returning to main")
    finally:
        print("Closing watering system")
    print()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    test_watering_system()
