import json

FILENAME = "contacts.json"


def load_contacts():
    try:
        with open(FILENAME) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_contacts(contacts):
    with open(FILENAME, "w") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts, name, phone):
    name = name.strip().title()
    phone = phone.strip()
    if not name or not phone.isdigit():
        print("Enter a name and a phone number with digits only")
        return
    contacts[name] = phone
    save_contacts(contacts)
    print(f"Saved {name}")


def list_contacts(contacts):
    if not contacts:
        print("No contacts")
    for name, phone in contacts.items():
        print(f"{name}: {phone}")


def search_contacts(contacts, text):
    found = {n: p for n, p in contacts.items() if text.lower() in n.lower()}
    list_contacts(found)


def delete_contact(contacts, name):
    name = name.strip().title()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"Deleted {name}")
    else:
        print("Not found")


def main():
    contacts = load_contacts()
    while True:
        print("1 Add  2 List  3 Search  4 Delete  5 Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_contact(contacts, input("Name: "), input("Phone: "))
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts, input("Search: ").strip())
        elif choice == "4":
            delete_contact(contacts, input("Name: "))
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Choose 1 to 5")


main()
