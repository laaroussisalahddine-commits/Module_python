import random


def capitalize_name(name: str) -> str:
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    i = 0
    while i < len(lowercase):
        if name and name[0] == lowercase[i]:
            return uppercase[i] + name[1:]
        i += 1
    return name


def data_alchemist() -> None:
    print("=== Game Data Alchemist ===\n")
    players = [
        "Alice", "bob", "Charlie",
        "dylan", "Emma", "Gregory",
        "john", "kevin", "Liam"
    ]
    print(f"Initial list of players: {players}")
    liste_capitalize = [capitalize_name(name) for name in players]
    print(f"New list with all names capitalized: {liste_capitalize}")
    only_cap = [name for name in players if name == capitalize_name(name)]
    print(f"New list of capitalized names only: {only_cap}")
    score_dict = {
        player: random.randint(0, 1000)
        for player in liste_capitalize
        }
    print(f"Score dict: {score_dict}")
    score_total = [score_dict[name] for name in score_dict]
    if liste_capitalize:
        average = sum(score_total) / len(liste_capitalize)
    else:
        average = 0
    print(f"Score average is {round(average, 2)}")
    high_scores = {
        key: score_dict[key] for key in score_dict
        if score_dict[key] > average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    data_alchemist()
