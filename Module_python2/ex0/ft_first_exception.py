def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    try:
        data_input = "20"
        print(f"\nInput data is '{data_input}'")
        nb = input_temperature(data_input)
        print(f"Temperature is now {nb}°C")

    except ValueError as e:
        print(f"\nCaught input_temperature error: {e}")

    try:
        data_input = "abc"
        print(f"\nInput data is '{data_input}'")
        nb = input_temperature(data_input)
        print(f"Temperature is now {nb}°C")

    except ValueError as e:
        print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
