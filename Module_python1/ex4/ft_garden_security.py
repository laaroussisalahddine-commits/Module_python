class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0

        self.set_height(height, False)
        self.set_age(age, False)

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
        print(
            f"Plant created: {
                self.name}: {
                self._height:.1f}cm, {
                self._age} days old\n")

    def after_update(self) -> None:
        print(
            f"Current state: {
                self.name}: {
                self._height:.1f}cm, {
                self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15, 10)
    rose.show()

    # Valid updates
    rose.set_height(25)
    rose.set_age(30)

    # Invalid updates
    rose.set_height(-5)
    rose.set_age(-10)

    rose.after_update()
