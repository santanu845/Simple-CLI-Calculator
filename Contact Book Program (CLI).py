# Contact Book Program (CLI)

contacts = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    contacts.append(contact)
    print("Contact added successfully!\n")


def view_contacts():
    if len(contacts) == 0:
        print("No contacts found.\n")
    else:
        print("\nContact List:")
        for contact in contacts:
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("---------------------")


def search_contact():
    search_name = input("Enter name to search: ")
    found = False
    
    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            print("\nContact Found:")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True
    
    if not found:
        print("Contact not found.\n")


def delete_contact():
    delete_name = input("Enter name to delete: ")
    
    for contact in contacts:
        if contact["name"].lower() == delete_name.lower():
            contacts.remove(contact)
            print("Contact deleted successfully!\n")
            return
    
    print("Contact not found.\n")


while True:
    print("\n--- Contact Book Menu ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting Contact Book...")
        break
    else:
        print("Invalid choice! Please try again.")