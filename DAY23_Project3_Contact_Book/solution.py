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

def is_valid(name, phone):
    return bool(name and phone.isdigit())

def add_contacts(contacts):
    name = input("Name: ").strip().title()
    phone = input("Phone: ").strip()
    if not is_valid(name,phone):
        print("INvalid record")
        return 
    contacts[name] = phone
    save_contacts(contacts)
    print(f"saved : {name}")

def find_contacts(contacts):
    name = input("Name: ").strip().title()
    print(contacts.get(name, 'Not found'))

def list_contacts(contacts):
    print("###### listing contacts #########")
    for name, phone in sorted(contacts.items()):
        print(f"{name}: {phone}")

contacts = load_contacts()
print(contacts)

while True:
    choice = input("1. ADD 2. FIND 3.LIST 4.QUIT ")
    if choice == '1':
        add_contacts(contacts)
    elif choice == '2':
        find_contacts(contacts)
    elif choice == '3':
        list_contacts(contacts)
    elif choice == '4':
        print("Good bye")
        break 
    else:
        print("Enter 1,2,3,4 ")