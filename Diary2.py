DIARY_TEXT = {
    0: ("This is the day one of my personal book, today I went to the mall and then I went to my apartament."),
    1: ("This is the day two of my personal book, today I didnt do anything."),
    2: ("This is the day three of my personal book, today I went to the school and met new people."),
}

def try_num(message):
    """Tries to convert the user input to an integer. If it fails, prints an error message and prompts again."""
    while True:
        try:
            num = int(input(message))
            return num
        except ValueError:
            print("Invalid input. Please enter a number.")

def menu():
    """Displays the menu options for the diary."""
    print("-" * 50)
    print("MENU")
    print("-" * 50 + "\n")
    for i in DIARY_TEXT.keys():
        print(f"[{i}]. Day {i + 1}")
    print("\n" + "-" * 50 + "\n")

def show_diary():
    """Displays the diary entry for the given day number."""
    num = try_num("Enter the day number: ")
    while num not in DIARY_TEXT.keys():
        print("Invalid input. Please enter a valid day number.")
        num = try_num("Enter the day number: ")
    print("\n" + DIARY_TEXT[num])

def run():
    """Runs the diary program, displaying the menu and showing the diary entry for the given day number."""
    menu()
    show_diary()

run()
