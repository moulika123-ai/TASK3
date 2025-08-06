import json
import os

# Global list to hold contacts
contacts = []

# Load contacts from file
def load_contacts():
    global contacts
    if os.path.exists("contacts.json"):
        with open("contacts.json", "r") as file:
            contacts = json.load(file)

# Save contacts to file
def save_contacts():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)

# Add a new contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    save_contacts()
    print("Contact added successfully!\n")

# View all contacts
def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return
    print("\n📒 Contact List:")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} - {c['phone']}")

# Search contact by name or phone
def search_contact():
    key = input("Enter name or phone number to search: ").lower()
    found = False
    for c in contacts:
        if key in c['name'].lower() or key in c['phone']:
            print("\n📇 Contact Found:")
            print(f"Name: {c['name']}")
            print(f"Phone: {c['phone']}")
            print(f"Email: {c['email']}")
            print(f"Address: {c['address']}\n")
            found = True
    if not found:
        print("Contact not found.\n")

# Update contact
def update_contact():
    view_contacts()
    try:
        num = int(input("Enter the contact number to update: "))
        if 0 < num <= len(contacts):
            contact = contacts[num - 1]
            print("Leave blank to keep existing value.")
            name = input(f"New name ({contact['name']}): ") or contact['name']
            phone = input(f"New phone ({contact['phone']}): ") or contact['phone']
            email = input(f"New email ({contact['email']}): ") or contact['email']
            address = input(f"New address ({contact['address']}): ") or contact['address']

            contacts[num - 1] = {
                "name": name,
                "phone": phone,
                "email": email,
                "address": address
            }
            save_contacts()
            print("Contact updated.\n")
        else:
            print("Invalid contact number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Delete contact
def delete_contact():
    view_contacts()
    try:
        num = int(input("Enter the contact number to delete: "))
        if 0 < num <= len(contacts):
            del contacts[num - 1]
            save_contacts()
            print("Contact deleted.\n")
        else:
            print("Invalid contact number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main Menu
def main():
    load_contacts()
    while True:
        print("\n📱 CONTACT MANAGER")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Try again.\n")

if __name__ == "__main__":
    main()
