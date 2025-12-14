import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for i in range(length):
        password += random.choice(characters)
    return password

while True:
    # Ask user if they want a password or to exit
    choice = input("\nDo you want to generate a password? (y/n): ").strip().lower()

    if choice == "n":
        print("Exiting password generator. Goodbye!")
        break
    elif choice != "y":
        print("Invalid choice. Please enter 'y' or 'n'.")
        continue

    # User input for length
    try:
        length = int(input("Enter the desired password length: "))
        if length <= 0:
            print("Length must be a positive integer.")
            continue
    except ValueError:
        print("Please enter a valid integer for length.")
        continue

    # Generate and display password
    password = generate_password(length)
    print("Generated Password:", password)
