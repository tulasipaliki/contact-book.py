contacts = {}

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        contacts[name] = phone
        print("Contact Added Successfully!")

    elif choice == "2":
        if contacts:
            print("\nContacts List:")
            for name, phone in contacts.items():
                print(f"{name} : {phone}")
        else:
            print("No Contacts Found!")

    elif choice == "3":
        name = input("Enter Name to Search: ")
        if name in contacts:
            print(f"{name} : {contacts[name]}")
        else:
            print("Contact Not Found!")

    elif choice == "4":
        name = input("Enter Name to Delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact Deleted Successfully!")
        else:
            print("Contact Not Found!")

    elif choice == "5":
        print("Exiting Contact Book...")
        break

    else:
        print("Invalid Choice! Please Try Again.")