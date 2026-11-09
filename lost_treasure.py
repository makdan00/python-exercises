rooms = {

    "entrance": {
        "text": (
            "\nYou wake up inside an abandoned mansion.\n"
            "There is a hallway, a dusty library and a locked door.\n"
        ),
        "exits": {
            "north": "hallway",
            "east": "library"
        }
    },

    "hallway": {
        "text": (
            "\nYou enter a dark hallway.\n"
            "You notice a strange staircase and a storage room.\n"
        ),
        "exits": {
            "south": "entrance",
            "north": "staircase",
            "east": "storage"
        }
    },

    "library": {
        "text": (
            "\nYou enter an old library.\n"
            "Books are scattered everywhere.\n"
            "You discover a golden key on a table.\n"
        ),
        "exits": {
            "west": "entrance"
        },
        "item": "golden key"
    },

    "storage": {
        "text": (
            "\nYou enter the storage room.\n"
            "You find an old torch.\n"
        ),
        "exits": {
            "west": "hallway"
        },
        "item": "torch"
    },

    "staircase": {
        "text": (
            "\nYou climb the staircase and reach the upper floor.\n"
            "There is a locked treasure room to the north.\n"
        ),
        "exits": {
            "south": "hallway",
            "north": "treasure"
        }
    },

    "treasure": {
        "text": (
            "\nYou reach the treasure room.\n"
            "A huge treasure chest stands in the middle.\n"
        ),
        "exits": {},
        "ending": True
    }
}


def move(current_room, command, inventory):

    if command == "quit":
        return "quit"

    if command == "take":

        if "item" in rooms[current_room]:
            item = rooms[current_room]["item"]

            if item not in inventory:
                inventory.append(item)
                print("You picked up:", item)
            else:
                print("You already have this item.")

        else:
            print("There is nothing to pick up here.")

        return current_room

    if command not in rooms[current_room]["exits"]:
        print("That is not a valid direction. Try again.")
        return current_room

    next_room = rooms[current_room]["exits"][command]

    if next_room == "treasure":

        if "golden key" not in inventory:
            print("The treasure room is locked. You need a golden key.")
            return current_room

        if "torch" not in inventory:
            print("The staircase is too dark. You need a torch.")
            return current_room

    return next_room


def play_game():

    current_room = "entrance"
    inventory = []

    print("=" * 45)
    print("       THE LOST TREASURE")
    print("=" * 45)

    print("\nFind the golden key and torch.")
    print("Use them to reach the treasure room.")
    print("Type quit whenever you want to leave.")

    while True:

        print(rooms[current_room]["text"])

        print("Inventory:", inventory)

        if current_room == "treasure":

            print("\nYou unlocked the chest!")
            print("Inside is a fortune in gold.")
            print("CONGRATULATIONS! YOU WIN!")
            break

        print("\nAvailable commands: north, south, east, west, take, quit")

        command = input("\nWhat would you like to do? ").lower().strip()

        next_room = move(current_room, command, inventory)

        if next_room == "quit":
            print("\nYou abandoned your adventure. GAME OVER!")
            break

        current_room = next_room