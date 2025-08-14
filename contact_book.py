contacts = []  


def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    print(f"Contact '{name}' added successfully.")

def view_contacts():
    if not contacts:
        print("No contacts found.")
        return
    print("\nContact List:")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} - {contact['phone']}")

def search_contact():
    keyword = input("Enter name or phone number to search: ").strip().lower()
    found_contacts = [
        c for c in contacts if keyword in c['name'].lower() or keyword in c['phone']
    ]
    if found_contacts:
        for contact in found_contacts:
            print_contact_details(contact)
    else:
        print(" No matching contacts found.")

def update_contact():
    search_name = input("Enter the name of the contact to update: ").strip().lower()
    for contact in contacts:
        if contact['name'].lower() == search_name:
            print("Leave blank if you don't want to change a field.")
            new_name = input(f"New name [{contact['name']}]: ").strip()
            new_phone = input(f"New phone [{contact['phone']}]: ").strip()
            new_email = input(f"New email [{contact['email']}]: ").strip()
            new_address = input(f"New address [{contact['address']}]: ").strip()

            if new_name:
                contact['name'] = new_name
            if new_phone:
                contact['phone'] = new_phone
            if new_email:
                contact['email'] = new_email
            if new_address:
                contact['address'] = new_address

            print(f"Contact '{contact['name']}' updated successfully.")
            return
    print("Contact not found.")

def delete_contact():
    search_name = input("Enter the name of the contact to delete: ").strip().lower()
    for contact in contacts:
        if contact['name'].lower() == search_name:
            contacts.remove(contact)
            print(f"Contact '{contact['name']}' deleted successfully.")
            return
    print("Contact not found.")

def print_contact_details(contact):
    print("\nContact Details:")
    print(f"Name: {contact['name']}")
    print(f"Phone: {contact['phone']}")
    print(f"Email: {contact['email']}")
    print(f"Address: {contact['address']}")

def main():
    while True:
        print("\n===== Contact Book Menu =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a valid option.")


if __name__ == "__main__":
    main()
