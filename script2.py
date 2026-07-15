import random
import string

passwords = {}

# Load existing passwords from file (if it exists)
try:
    with open("password.txt", "r") as file:
        for line in file:
            website, pw = line.strip().split(":")
            passwords[website] = pw
except FileNotFoundError:
    pass


def generate_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(8))


def save_all():
    with open("password.txt", "w") as file:
        for site, pw in passwords.items():
            file.write(f"{site}:{pw}\n")


while True:
    print("\n---- PERSONAL PASSWORD MANAGER ----")
    print("1. Save password")
    print("2. Generate password")
    print("3. View passwords")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number (1-4).")
        continue

    if choice == 1:
        site = input("Enter website: ")
        pw = generate_password()
        passwords[site] = pw
        save_all()
        print(f"Saved password for {site}: {pw}")

    elif choice == 2:
        print("Generated password:", generate_password())

    elif choice == 3:
        if not passwords:
            print("No passwords saved yet.")
        else:
            for site, pw in passwords.items():
                print(site, ":", pw)

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice, try again.")