
import time

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
        print()


def play_game():
    inventory = []

    slow_print("\n=== ESCAPE FROM STATION ORION ===")
    slow_print("\nYou wake up on the cold metal floor of a space station.")
    slow_print("\nRed emergency sirens flash silently.")
    slow_print("\nOxygen is running low. You must reach the escape pod.")

    slow_print("\n CENTRAL HUB")
    slow_print("You see two doors.")
    slow_print("1. Research Lab")
    slow_print("2. Engineering Room")

    choice = input("\nWhere do you want to go? ")

    if choice == "1":
        slow_print("\nYou enter the research lab.")
        slow_print("\nYou find a mysterious access card!")
        inventory.append("\nAccess Card")

    elif choice == "2":
        slow_print("\nYou enter the engineering room.")
        slow_print("\nYou find a repair toolkit.")
        inventory.append("Repair Toolkit")

    else:
        slow_print("Invalid choice. Try again.")

    slow_print("\nYour inventory:")
    print(inventory)


play_game()
