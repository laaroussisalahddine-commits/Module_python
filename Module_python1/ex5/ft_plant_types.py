class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0

        self.set_height(height, False)
        self.set_age(age, False)

    def grow(self) -> None:
        self._height += 2.1

    def age(self) -> None:
        self._age += 1

    def set_height(self, height: float, display: bool = True) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = round(height, 1)
            if display:
                print(f"Height update: {self._height}cm")

    def set_age(self, age: int, display: bool = True) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected\n")
        else:
            self._age = age
            if display:
                print(f"Age update: {self._age} days\n")

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old\n")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")



class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = round(trunk_diameter, 1)


    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self):
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.Nutritional_value = 0.0

    def grow(self) -> None:
        super().grow()
        self.Nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.Nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.Nutritional_value:.0f}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    # Flower :
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()

    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    # Tree :
    print("\n=== Tree")
    oak = Tree("Oak", 200, 356, 5)
    oak.show()

    print("[asking the oak to produce shade]")
    oak.produce_shade()

    # Vegetable :
    print("\n=== Vegetables")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.show()

    print("[make tomato grow and age for 20 days]")
    for day in range(20):
        tomato.grow()
        tomato.age()

    tomato.show()
