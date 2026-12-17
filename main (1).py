"""Interactive command-line interface."""
from cipher import process_message

def display_menu():
    """Print the available menu options."""
    print("\n=== STRING ENCRYPTION / DECRYPTION ===")
    print("1. Caesar encryption")
    print("2. Caesar decryption")
    print("3. Vigenere encryption")
    print("4. Vigenere decryption")
    print("5. Exit")

def get_user_choice():
    """Read the menu selection."""
    return input("Choose an option (1-5): ").strip()

def get_message():
    """Read the user's message."""
    return input("Enter your message: ")

def get_key(algorithm):
    """Read the numeric or keyword key."""
    prompt = "Enter the numeric shift key: " if algorithm == "caesar" else "Enter the Vigenere keyword: "
    return input(prompt).strip()

def get_operation(choice):
    """Map a menu choice to an algorithm and operation."""
    options = {
        "1": ("caesar", "encrypt"),
        "2": ("caesar", "decrypt"),
        "3": ("vigenere", "encrypt"),
        "4": ("vigenere", "decrypt"),
    }
    return options.get(choice)

def show_result(operation, result):
    """Display the operation result."""
    label = "Encrypted" if operation == "encrypt" else "Decrypted"
    print(f"{label} result: {result}")

def run_cli():
    """Run the menu until the user selects Exit."""
    while True:
        display_menu()
        choice = get_user_choice()
        if choice == "5":
            print("Goodbye!")
            break
        selected = get_operation(choice)
        if selected is None:
            print("Invalid option. Please choose 1-5.")
            continue
        algorithm, operation = selected
        message = get_message()
        key = get_key(algorithm)
        try:
            result = process_message(algorithm, operation, message, key)
            show_result(operation, result)
        except ValueError as error:
            print(f"Input error: {error}")

if __name__ == "__main__":
    run_cli()
