import sys


def affichage_argv() -> None:
    argc = len(sys.argv)
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if argc == 1:
        print("No arguments provided!")
    else:
        i = 1
        print(f"Arguments received: {argc - 1}")
        while i < argc:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {argc}")


if __name__ == "__main__":
    affichage_argv()
