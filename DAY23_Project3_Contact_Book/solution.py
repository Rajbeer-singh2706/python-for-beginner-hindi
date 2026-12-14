import json

FILE_NAME = "contacts.json"

def load_contacts():
    try:
        with open(FILE_NAME) as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=2)

def add_contact(contacts):
    name = input("Name: ").strip().title()
    phone = input("Phone: ").strip()
    if not name or not phone.isdigit():
        print("Invalid name or phone")
        return
    contacts[name] = phone
    save_contacts(contacts)
    print(f"Saved {name}")

def find_contact(contacts):
    name = input("Name: ").strip().title()
    print(contacts.get(name, "Not found"))

def list_contacts(contacts):
    for name, phone in sorted(contacts.items()):
        print(f"{name}: {phone}")

contacts = load_contacts()
while True:
    choice = input("1 Add, 2 Find, 3 List, 4 Quit: ")
    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        find_contact(contacts)
    elif choice == "3":
        list_contacts(contacts)
    elif choice == "4":
        print("Bye")
        break
    else:
        print("Choose 1 to 4")
