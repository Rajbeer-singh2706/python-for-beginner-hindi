import json

FILENAME = "contacts.json"


def load_contacts():
    # TODO: return the saved dictionary, or {} if the file is missing
    return {}


def save_contacts(contacts):
    # TODO: write the dictionary to FILENAME as JSON
    pass


def add_contact(contacts, name, phone):
    # TODO: clean the name, store the phone, save
    pass


def list_contacts(contacts):
    # TODO: print each contact, or "No contacts"
    pass


def search_contacts(contacts, text):
    # TODO: print the contacts whose name contains the text
    pass


def delete_contact(contacts, name):
    # TODO: delete the contact if it exists, save
    pass


def main():
    contacts = load_contacts()
    while True:
        print("1 Add  2 List  3 Search  4 Delete  5 Quit")
        choice = input("Choose: ").strip()
        if choice == "5":
            print("Goodbye")
            break
        # TODO: handle choices 1 to 4


main()
