import random


ACHIEVEMENTS = [
    "First Steps",
    "Boss Slayer",
    "Master Explorer",
    "Treasure Hunter",
    "Speed Runner",
    "Survivor",
    "Untouchable",
    "Strategist",
    "World Savior",
    "Crafting Genius",
    "Collector Supreme",
    "Unstoppable",
    "Sharp Mind",
    "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    n = random.randint(1, len(ACHIEVEMENTS))
    player = random.sample(ACHIEVEMENTS, n)
    return set(player)


def achievement_tracker() -> None:
    # Create players
    print("=== Achievement Tracker System ===\n")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    # Display players
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    # Union
    res = alice.union(bob, charlie, dylan)
    print(f"\nAll distinct achievements: {res}")
    # Intersection
    res = alice.intersection(bob, charlie, dylan)
    print(f"\nCommon achievements: {res}")
    # Exclusive achievements
    other = bob.union(charlie, dylan)
    print(f"\nOnly Alice has: {alice.difference(other)}")
    other = alice.union(charlie, dylan)
    print(f"Only Bob has: {bob.difference(other)}")
    other = bob.union(alice, dylan)
    print(f"Only Charlie has: {charlie.difference(other)}")
    other = bob.union(charlie, alice)
    print(f"Only Dylan has: {dylan.difference(other)}")
    # Missing achievements
    catalogue = set(ACHIEVEMENTS)

    print(f"\nAlice is missing: {catalogue.difference(alice)}")
    print(f"Bob is missing: {catalogue.difference(bob)}")
    print(f"Charlie is missing: {catalogue.difference(charlie)}")
    print(f"Dylan is missing: {catalogue.difference(dylan)}")


if __name__ == "__main__":
    achievement_tracker()
