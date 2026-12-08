class Player:
    def __init__(self, name) -> None:
        self.name: str = name
        self.health: int = 100
        self.health_max: int = 100
        self.hunger: int = 100
        self.hunger_max: int = 100
        self.days_survived: int = 0
        self.wanted: bool = False
        self.money: int = 0
        self.stamina: int = 90

    def display(self) -> None:
        print("=== YOUR STATS ===")
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Hunger: {self.hunger}")
        print(f"Days Survived: {self.days_survived}")
        print(f"Wanted: {"yes" if self.wanted else "no"})")
        print(f"money{self.money}")

    def clamp_stats(self):
        if self.health > self.health_max:
            self.health = self.health_max
        if self.hunger > self.hunger_max:
            self.hunger = self.hunger_max
        if self.money < 0:
            self.money = 0

def create_player(name) -> Player:
    player = Player(name)
    return player