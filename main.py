import os
from config import NAME, MENU

order = []

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def place_order():
    cls()
    item = input("Wat wilt u bestellen? ").lower()
    if not item in MENU:
        print(f"Onze excuses, wij hebben helaas geen {item.capitalize()}.")
    else:
        order.append(item)
        if not input(f"{item} is aan uw bestelling toegevoegd is dat alles? (Y/n): ").lower() in ['', 'y']:
            place_order()

def finalize_order():
    cls()
    price = 0
    for item in order:
        price += MENU[item]
    print(f"Uw bestelling is geplaatst (€{price})")
    input()
    exit()

def view_order():
    cls()
    print("\nBESTELLING:\n")
    for item in order:
        print(f"{item.capitalize()}:\t€{MENU[item]}")

def menu():
    cls()
    print("\nMENU:\n")
    for item, price in MENU.items():
        print(f"{item.capitalize()}:\t€{price}")

def hoofdmenu():
    cls()
    print(f"Welkom in Restaurant {NAME}!\n")
    print("Selecteer een optie!")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    print("4 - bekijk bestelling")
    match input("> "):
        case "1": menu()
        case "2": place_order()
        case "3": finalize_order()
        case "4": view_order()
        case "exit": exit()
        case _: hoofdmenu()
    input("\n> return")
    hoofdmenu()

def main():
    hoofdmenu()

if __name__ == "__main__":
    main()