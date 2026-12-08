from player import Player, create_player
from crime_types import uintz

import sys
import time
import subprocess
import os
import random


def clear_screen() -> None:
    subprocess.call(["cls" if os.name == "nt" else "clear"])


class Crime:
    def __init__(self, name) -> None:
        self.player: Player = create_player(name)

    @staticmethod
    def main_menu() -> None:
        clear_screen()
        print("=== CRIME PY EDITION ===")
        print()
        print("1. Play")
        print("2. Exit")

    def main(self) -> uintz:
        self.main_menu()
        choice = int(input("> "))
        if choice == 1:
            while True:
                clear_screen()
                self.player.hunger -= 5
                self.player.health -= 2
                if self.player.wanted:
                    print("You are wanted by the police!")
                    caught = random.randint(1, 50)
                    if caught == 1:
                        print("You are caught by the police! You lost.")
                        input("Press any key to continue...")
                        break
                if self.player.health <= 0:
                    print("You are dead!")
                    input("Press any key to continue...")
                    break
                if self.player.hunger <= 0:
                    print("You are dead!")
                    input("Press any key to continue...")
                    break
                if self.player.days_survived == 5 and self.player.wanted:
                    print("You start feeling like you're being watched.")
                    input("Press any key to continue...")

                if self.player.days_survived == 10 and not self.player.wanted:
                    print("You have survived for 10 days without getting caught. You feel safe.")
                    input("Press any key to continue...")


                if self.player.days_survived == 15:
                    print("You have survived for 15 days without getting caught.")
                    if self.player.wanted:
                        print("You are still wanted by the police. Be careful.")
                    input("Press any key to continue...")
                if self.player.days_survived == 20:

                    print("You have survived for 20 days without getting caught.")
                    print("You win!")
                    input("Press any key to continue...")
                    time.sleep(5)
                    return uintz(0)
                self.player.display()
                print("1. Eat")
                print("2. Sleep")
                print("3. Work")
                print("4. Commit Crime")
                print("5. Exit")
                choice: int = int(input("> "))
                if choice == 1:
                    if self.player.hunger >= 100:
                        print("You are not hungry.")
                        continue
                    if self.player.money <= 5:
                        print("You can't afford any more food.")
                        continue
                    self.player.hunger += 10
                    self.player.money -= 5
                    self.player.clamp_stats()

                elif choice == 2:
                    if self.player.stamina >= 100:
                        print("You are already fully rested.")
                        continue
                    self.player.stamina += 20
                    self.player.health += 5

                elif choice == 3:
                    if self.player.stamina <= 5:
                        print("You are too tired to work.")
                        continue
                    self.player.stamina -= 20
                    self.player.money += 10
                    self.player.hunger -= 5

                elif choice == 4:
                    if self.player.stamina <= 10:
                        print("You are too tired to commit crimes.")
                        continue
                    self.player.wanted = True
                    self.player.stamina -= 25
                    self.player.money += 50
                    self.player.hunger -= 5
                    
                self.player.days_survived += 1

        elif choice == 2:
            print("The game will now close...")
            time.sleep(1)
            return uintz(0)
        return uintz(0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("You didn't provide a player name. Defaulting to 'Player'.")
    game: Crime = Crime(sys.argv[1] if len(sys.argv) >= 2 else "Player")
    sys.exit(int(game.main()))
