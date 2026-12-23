import sys
from typing import IO


def transform_data(content: str) -> str:
    new_content = ""
    for char in content:
        if char == "\n":
            new_content += "#"
        new_content += char
    if content and content[-1:] != "\n":
        new_content += "#"
    return new_content


def ft_archive_creation() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    filename = sys.argv[1]
    print(f"Accessing file '{filename}'")
    try:
        file: IO[str] = open(filename, "r")
    except OSError as e:
        print(f"Error opining file '{filename}' : {e}")
        return
    try:
        print("---")
        content = file.read()
        print(content, end="" if content[-1:] == "\n" else "\n")
        print("---")
    except OSError as e:
        print(f"Error reading file '{filename}': {e}")
        return
    finally:
        file.close()
        print(f"File '{filename}' closed.")
    try:
        print("Transform data:")
        new_content = transform_data(content)
        print("---")
        print(new_content, end="" if new_content[-1:] == "\n" else "\n")
        print("---")
    except OSError as e:
        print(f"Error reading file '{filename}': {e}")
    finally:
        print(f"File '{filename}' closed.")
    file_name = input("Enter new file name (or empty):")
    if not file_name:
        print("Not saving data.")
        return
    try:
        new_file: IO[str] = open(file_name, "w")
        new_file.write(new_content)
        new_file.close()
    except OSError as e:
        print(f"Error writing file '{file_name}': {e}")
        return
    print(f"Saving data to '{file_name}'")
    print(f"Data saved in file '{file_name}'")


if __name__ == "__main__":
    ft_archive_creation()
