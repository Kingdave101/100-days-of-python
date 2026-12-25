print("Welcome to David's Treasure Island. \nYour Mission is to find he treasure.")
Direction = input("\nYour'e at a cross road. Where do you want to go? Type 'left' or 'right' ").lower()

if Direction in ("right", "r"):
    print("Oops! Game Over.")
elif Direction in ("left", "l"):
    river_stop = input("Great! You're at a river. Do you want to swim or wait for a boat? ").lower()

    if river_stop in ("swim", "s"):
        print("Oops! Game Over.")
    elif river_stop in ("wait", "boat", "w"):
        door = input("Choose a door: red, blue, or yellow: ").lower()

        if door in ("yellow", "y"):
            print("You found the treasure! You Win!")
        elif door in ("red", "r"):
            print("Oops! Game Over.")
        elif door in ("blue", "b"):
            print("Oops! Game Over.")
        else:
            print("Oops! Game Over.")
    else:
        print("Oops! Game Over.")
else:
    print("Oops! Game Over.")