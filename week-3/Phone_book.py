contacts = {}

def add_contact():
    name = input("Enter name: ")
    if name in contacts:
        print("This contact already exists.")
    else:
        number = input("Enter phone number: ")
        contacts[name] = number
        print("Contact added!")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print("Phone number:", contacts[name])
    else:
        print("Contact not found.")

def update_contact():
    name = input("Enter name to update: ")
    if name in contacts:
        number = input("Enter new phone number: ")
        contacts[name] = number
        print("Number updated!")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted!")
    else:
        print("Contact not found.")

while True:
    print("\n--- PHONE BOOK ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Number")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5" or choice == "Exit" or choice == "exit":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please enter 1 to 5.")