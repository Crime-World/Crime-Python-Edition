from crime_types import uintz

class Player:
    def __init__(self, name) -> None:
        self.name: str = name
        self.health: uintz = uintz(100)
        self.health_max: uintz = uintz(100)
        self.hunger: uintz = uintz(100)
        self.hunger_max: uintz = uintz(100)
        self.days_survived: uintz = uintz(0)
        self.wanted: bool = False
        self.money: uintz = uintz(0)
        self.stamina: uintz = uintz(90)

    def display(self) -> None:
        print("=== YOUR STATS ===")
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Hunger: {self.hunger}")
        print(f"Days Survived: {self.days_survived}")
        print(f"Wanted: {"yes" if self.wanted else "no"})")
        print(f"Money: {self.money}")
        print(f"Stamina: {self.stamina}")

    def clamp_stats(self) -> None:
        if self.health > self.health_max:
            self.health = self.health_max
        if self.hunger > self.hunger_max:
            self.hunger = self.hunger_max
        if self.money < uintz(0):
            self.money = uintz(0)

def create_player(name) -> Player:
    player = Player(name)
    return player