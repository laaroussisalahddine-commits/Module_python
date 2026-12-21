import sys


def find_option(lst: list, inventory: dict, option: int) -> list:
    if not lst:
        return []
    key = lst[0]
    value = inventory[key]
    for item in lst:
        quantity = inventory[item]
        if option == 0 and quantity > value:
            key = item
            value = quantity
        elif option == 1 and quantity < value:
            key = item
            value = quantity
    return [key, value]


def inventory_append() -> dict:
    inventory = {}
    for arg in sys.argv[1:]:
        temp = arg.split(":")
        if len(temp) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item, quantity = temp
        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue
        try:
            inventory[item] = int(quantity)
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")
    return inventory


def inventory_analysis() -> None:
    if len(sys.argv) == 1:
        return
    print("=== Inventory System Analysis ===")
    inventory = inventory_append()
    print(f"Got inventory: {inventory}")
    lst = list(inventory.keys())
    print(f"Item list: {lst}")
    total = sum(inventory.values())
    lenght = len(inventory)
    print(f"Total quantity of the {lenght} items: {total}")
    for arg in lst:
        quantity = inventory[arg]
        if total != 0:
            res = (quantity / total) * 100
        else:
            res = 0.0
        print(f"Item {arg} represents {round(res, 1)}%")
    key, maximum = find_option(lst, inventory, 0)
    print(f"Item most abundant: {key} with quantity {maximum}")
    key, minumum = find_option(lst, inventory, 1)
    print(f"Item least abundant: {key} with quantity {minumum}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    inventory_analysis()
