phone_book = {}


def add_contact():
    name = input("Enter name: ").strip()
    if name in phone_book:
        print("Contact already exists. Use update to change the number.")
    else:
        number = input("Enter phone number: ").strip()
        phone_book[name] = number
        print("Contact added successfully.")


def search_contact():
    name = input("Enter name to search: ").strip()
    if name in phone_book:
        print(f"{name}: {phone_book[name]}")
    else:
        print("Contact not found.")


def update_contact():
    name = input("Enter name to update: ").strip()
    if name in phone_book:
        number = input("Enter new phone number: ").strip()
        phone_book[name] = number
        print("Contact updated successfully.")
    else:
        print("Contact not found.")


def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in phone_book:
        del phone_book[name]
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


while True:
    print("\n--- Phone Book Menu ---")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update number")
    print("4. Delete contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")
