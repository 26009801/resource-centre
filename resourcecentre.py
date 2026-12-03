# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

c = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]
l = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")


def menu():
    x = -1
    # valid choices are MENU_MIN to MENU_MAX (MENU_MIN = Quit)
    while not MENU_MIN <= x <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("0. Quit")
        x = int(input("Enter your choice >"))
        if not MENU_MIN <= x <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return x


def add_item():
    print_header("Add an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == TYPE_CAMERA:
        tag = input("Enter asset tag >")
        desc = input("Enter description >")
        c.append([tag, desc, AVAILABLE, ""])
        print("Digital camera added.")
    elif t == TYPE_LAPTOP:
        tag = input("Enter asset tag >")
        desc = input("Enter description >")
        l.append([tag, desc, AVAILABLE, ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")


def display_items():
    print_header("Display available items")
    for i in c:
        if i[2] == AVAILABLE:
            print(i[0], i[1])
    for i in l:
        if i[2] == AVAILABLE:
            print(i[0], i[1])


def loan_item():
    print_header("Loan an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == TYPE_CAMERA:
        for i in c:
            if i[2] == AVAILABLE:
                print(i[0], i[1])
        tag = input("Enter asset tag >")
        d = input("Enter due date >")
        for i in c:
            if i[0] == tag:
                if i[2] == AVAILABLE:
                    i[2] = LOANED
                    i[3] = d
                    print("Camera", tag, "loaned out.")
    elif t == TYPE_LAPTOP:
        for i in l:
            if i[2] == AVAILABLE:
                print(i[0], i[1])
        tag = input("Enter asset tag >")
        d = input("Enter due date >")
        for i in l:
            if i[0] == tag:
                if i[2] == AVAILABLE:
                    i[2] = LOANED
                    i[3] = d
                    print("Laptop", tag, "loaned out.")
    else:
        print("Invalid item type.")


def return_item():
    print_header("Return an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == TYPE_CAMERA:
        tag = input("Enter asset tag >")
        for i in c:
            if i[0] == tag:
                i[2] = AVAILABLE
                i[3] = ""
                print("Camera", tag, "returned.")
    elif t == TYPE_LAPTOP:
        tag = input("Enter asset tag >")
        for i in l:
            if i[0] == tag:
                i[2] = AVAILABLE
                i[3] = ""
                print("Laptop", tag, "returned.")
    else:
        print("Invalid item type.")


def display_counts():
    pass


def go():
    choice = menu()
    while choice != MENU_MIN:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")
        choice = menu()

    print("Good bye.")


def tag_unused():
    return "___never___"


go()