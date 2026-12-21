import math


def get_player_pos() -> tuple:
    while True:
        data = input("Enter new coordinates as floats in format 'x,y,z': ")
        formats = data.split(",")
        if len(formats) != 3:
            print("Invalid syntax")
            continue
        position: tuple[float, ...] = ()
        for arg in formats:
            try:
                position += (float(arg),)
            except ValueError as e:
                print(f"Error on parameter '{arg}': {e}")
                break
        if len(position) == 3:
            return position


def calcule_distance(p1: tuple, p2: tuple) -> float:
    x1, y1, z1 = p1
    x2, y2, z2 = p2

    return math.sqrt(
            (x2-x1)**2 +
            (y2-y1)**2 +
            (z2-z1)**2
    )


def distance() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    pos1 = get_player_pos()
    x, y, z = pos1
    print(f"Got a first tuple: {pos1}")
    print(
        f"It includes: "
        f"X={x}, "
        f"Y={y}, "
        f"Z={z}"
    )
    center = (0, 0, 0)
    res = calcule_distance(center, pos1)
    print(f"Distance to center: {round(res, 4)}")
    print("\nGet a second set of coordinates")
    pos2 = get_player_pos()
    res = calcule_distance(pos1, pos2)
    print(f"Distance between the 2 sets of coordinates: {round(res, 4)}")


if __name__ == "__main__":
    distance()
