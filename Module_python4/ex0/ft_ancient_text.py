import sys
from typing import IO


def ft_ancient_text() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")
    filename = sys.argv[1]
    try:
        file: IO[str] = open(filename, "r")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return
    try:
        print("---")
        content = file.read()
        print(content, end="" if content[-1:] == "\n" else "\n")
        print("---")
    except OSError as e:
        print(f"Error reading file '{filename}': {e}")
    finally:
        file.close()
        print(f"File '{filename}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
