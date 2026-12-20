def input_temperature(temp_str: str) -> int:
    nb = int(temp_str)
    if nb > 40:
        raise ValueError(f"{nb}°C is too hot for plants (max 40°C)")
    elif nb < 0:
        raise ValueError(f"{nb}°C is too cold for plants (min 0°C)")
    return nb


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    for data_input in ["25", "abc", "100", "-50"]:
        try:
            print(f"\nInput data is '{data_input}'")
            nb = input_temperature(data_input)
            print(f"Temperature is now {nb}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
