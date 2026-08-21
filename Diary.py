VAR = ["Day 1", "Day 2", "Day 3"]

def get_num(message):
    """Prompts the user for a number and returns it."""
    while True:
        try:
            num = int(input(message))
            return num
        except ValueError:
            print("Invalid input. Please enter a option.")

def calc_day1():
    """Prints the day one of my personal book."""
    print("This is the day one of my personal book, today I went to the mall and then I went to my apartament.")

def calc_day2():
    """Prints the day two of my personal book."""
    print("This is the day two of my personal book, today I didnt do anything.")

def calc_day3():
    """Prints the day three of my personal book."""
    print("This is the day three of my personal book, today I went to the school and met new people.")

days = {
    0: calc_day1,
    1: calc_day2,
    2: calc_day3
}

def menu():
    """Prints the menu of the program."""
    print("-" * 50)
    print("MENU")
    print("-" * 50 + "\n")
    for i in range(len(VAR)):
        print(f"[{i}]. {VAR[i]}")

def calc():
    """Runs the calculator based on the user's choice."""
    num = get_num("Choose a option: ")
    while num not in range(len(VAR)):
        print("Invalid input. Please enter a valid option.")
        num = get_num("Choose a option: ")
    days[num]()

def run():
    """Runs the program."""
    menu()
    calc()

run()
