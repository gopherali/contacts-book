import json
import csv
import os
from datetime import datetime
from operator import index
from tokenize import group

CONTACT_FILE = "contacts.json"
BACKUP_FILE = "backup.json"
PASSWORD_FILE = "password.txt"

contacts = []
deleted_stack = []


def load_contacts():

    global contacts
    if not os.path.exists(CONTACT_FILE):
        contacts = []
        return

    try:
        with open(CONTACT_FILE, "r") as file:
            contacts = json.load(file)

    except:
        contacts = []


def save_contacts():

    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


def password_exists():

    return os.path.exists(PASSWORD_FILE)


def create_password():

    print("\ncreate a password.")

    password = input("Enter password: ")

    with open(PASSWORD_FILE, "w") as file:
        file.write(password)

    print("password created.")


def login():

    if not password_exists():
        create_password()

    with open(PASSWORD_FILE) as file:
        real_password = file.read()

    attempts = 3

    while attempts > 0:

        password = input("Enter password: ")

        if password == real_password:
            print("login successful.\n")
            return True

        attempts -= 1
        print(f"Wrong password. Attempts left: {attempts}")

    return False


def change_password():

    with open(PASSWORD_FILE, "r") as file:
        current = file.read()

    old = input("Enter old password: ")

    if old != current:
        print("Incorrect passwor")
        return
    new = input("Enter new password: ")

    with open(PASSWORD_FILE, "w") as file:
        file.write(new)

    print("password changed.")


def backup_contacts():

    with open(BACKUP_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

    print("backup created.")

def restore_backup():

    global contacts

    if not os.path.exists(BACKUP_FILE):
        print("backup not found.")
        return

    with open("backup.json", "r") as file:
        contacts = json.load(file)

    save_contacts()

    print("backup restored.")


def valid_phone(phone):

    if not phone.isdigit():
        return False

    if len(phone) != 10:
        return False

    return True


def phone_exists(phone):

    for contact in contacts:

        if contact["phone"] == phone:
            return True

    return False


def email_exists(email):

    for contact in contacts:
        if contact["email"].lower() == email.lower():
            return True

    return False


def pause():

    input("Press enter to continue...")


def header(title):

    print("\n" + "=" * 45)
    print(title.center(45))
    print("=" * 45)


def make_contact(name,
                 phone,
                 email,
                 group,
                 birthday,
                 favorite=False,
                 emergency=False):
    return  {
        "name": name.title(),
        "phone": phone,
        "email": email.lower(),
        "group": group.title(),
        "birthday": birthday,
        "favorite": favorite,
        "emergency": emergency
    }


def find_contacts(index):

    if index < 0 or index >= len(contacts):
        return None

    return contacts[index]


def print_contacts(contact, number=None):

    if number is not None:
        print(f"\nCOntact #{number}")

    print("-" * 35)
    print(f"Name      : {contact['name']}")
    print(f"Phone     : {contact['phone']}")
    print(f"Email     : {contact['email']}")
    print(f"Group     : {contact['group']}")
    print(f"Birthday  : {contact['birthday']}")
    print(f"Favorite  : {contact['favorite']}")
    print(f"Emergency : {contact['emergency']}")
    print("-" * 35)

def total_contacts():
    return len(contacts)


def favorite_contacts():

    count = 0

    for contact in contacts:

        if contact["favorite"]:
            count += 1

    return count


def emergency_contacts():

    count = 0

    for contact in contacts:

        if contact["emergency"]:
            count += 1

    return count


def gmail_count():

    count = 0

    for contact in contacts:

        if contact["email"].endswith("@gmail.com"):
            count += 1

    return count


def yahoo_count():

    count = 0

    for contact in contacts:

        if contact["email"].endswith("@yahoo.com"):
            count += 1

    return count


load_contacts()


def show_contacts():

    header("CONTACT LIST")

    if not contacts:
        print("No contacts found.")
        return

    for i, contact in enumerate(contacts, start=1):
        print(contact, i)

    print(f"\nTotal Contacts : {len(contacts)}")


def add_contact():

    header("ADD CONTACT")

    name = input("Enter contact name: ")

    if name == "":
        print("Contact name cannot be empty.")
        return

    phone = input("Enter contact phone number: ")

    if not valid_phone(phone):
        print("Invalid phone number.")
        return

    if phone_exists(phone):
        print("Contact already exists.")
        return

    email = input("Enter contact email: ")

    if email_exists(email):
        print("Contact already exists.")
        return

    group = input("Group (family/friends/work/etc): ").strip()

    if group == "":
        group = "General"

    birthday = input("Enter birthday: (DD/MM/YYYY): ").strip()

    favorite = input("Favorite (yes/no): ").lower() == "yes"

    emergency = input("Emergency (yes/no): ").lower() == "yes"

    contact = make_contact(name,
                           phone,
                           email,
                           group,
                           birthday,
                           favorite,
                           emergency
    )

    contacts.append(contact)

    save_contacts()

    print("\nContact added successfully.")


def edit_contact():

    header("EDIT CONTACT")

    if not contacts:
        print("No contacts found.")
        return

    show_contacts()

    try:
        number = int(input("\nEnter contact number: "))

    except ValueError:
        print("Invalid contact number.")
        return

    number -= 1

    contact = find_contacts(number)

    if contact is None:
        print("Contact does not exist.")
        return

    print("\nLeave blank to keep the current value.\n")

    name = input(f"Name ({contact['name']}): ").strip()

    if name:
        contact["name"] = name.title()

    phone = input(f"Phone ({contact['phone']}): ").strip()

    if phone:

        if not valid_phone(phone):
            print("Invalid phone.")
            return

        duplicate = False

        for c in contacts:
            if c != contact and c["phone"] == phone:
                duplicate = True
                break

        if duplicate:
            print("Phone already exists.")
            return

        contact["phone"] = phone

    email = input(f"Email ({contact['email']}): ").strip()

    if email:

        if not email_exists(email):
            print("Invalid email.")
            return

        duplicate = False

        for c in contacts:
            if c != contact and c["email"].lower() == email.lower():
                duplicate = True
                break

        if duplicate:
            print("Email already exists.")
            return

        contact["email"] = email.lower()

    group = input(f"Group ({contact['group']}): ").strip()

    if group:
        contact["group"] = group.title()

    birthday = input(f"Birthday ({contact['birthday']}): ").strip()

    if birthday:
        contact["birthday"] = birthday

    fav = input(
        f"Favorite ({'Yes' if contact['favorite'] else 'No'}) (y/n): "
    ).lower()

    if fav == "y":
        contact["favorite"] = True

    elif fav == "n":
        contact["favorite"] = False

    emergency = input(
        f"Emergency ({'Yes' if contact['emergency'] else 'No'}) (y/n): "
    ).lower()

    if emergency == "y":
        contact["emergency"] = True

    elif emergency == "n":
        contact["emergency"] = False

    save_contacts()

    print("\nContact updated successfully.")


def deleted_contact():

    header("DELETE CONTACT")

    if not contacts:
        print("No contacts found.")
        return

    show_contacts()

    try:
        number = int(input("\nEnter contact number: ")) - 1

    except ValueError:
        print("Invalid contact number.")
        return

    contact = find_contacts(number)

    if contact is None:
        print("Contact does not exist.")
        return

    confirm = input("\nAre you sure you want to delete this contact? (y/n): ").lower()

    if confirm != "y":
        print("\ncancelled")
        return

    deleted_stack.append(contact.copy())

    contacts.pop(number)

    save_contacts()

    print("\nContact deleted successfully.")


def undo_delete():

    header("UNDO DELETE")

    if not deleted_stack:
        print("No contacts found.")
        return

    contact = deleted_stack.pop()

    contact.append(contact)

    save_contacts()

    print("\nContact restored successfully.")


def search_contact():

    header("SEARCH CONTACT")

    if not contacts:
        print("No contacts found.")
        return

    keyword = input("search for(name, phone, email): ").strip().lower()

    found = False

    for i, contact in enumerate(contacts, start=1):
        if(keyword in contact["name"].lower() or keyword in contact["phone"] or keyword in contact["email"].lower()):
            print_contacts(contact, i)
            found = True

    if not found:
        print("No contacts found.")


def sort_contacts():

    header("SORT CONTACTS")

    if not contacts:
        print("No contacts available.")
        return

    print("1. A-Z")
    print("2. Z-A")

    choice = input("Choose: ")

    if choice == "1":

        contacts.sort(
            key=lambda contact: contact["name"]
        )

        print("Sorted A-Z.")

    elif choice == "2":

        contacts.sort(
            key=lambda contact: contact["name"],
            reverse=True
        )

        print("Sorted Z-A.")

    else:
        print("Invalid option.")
        return

    save_contacts()


def show_favorites():

    header("FAVORITE CONTACTS")

    found = False

    for i, contact in enumerate(contacts, start=1):

        if contact["favorite"]:

            print_contacts(contact, i)

            found = True

    if not found:
        print("No favorite contacts.")


def show_emergency_contacts():

    header("EMERGENCY CONTACTS")

    found = False

    for i, contact in enumerate(contacts, start=1):

        if contact["emergency"]:

            print_contacts( contact, i)

            found = True

    if not found:
        print("No emergency contacts.")


def show_birthdays():

    header("BIRTHDAY CONTACTS")

    today = datetime.now().strftime("%d/%m")

    found = False

    for i, contact in enumerate(contacts, start=1):

        birthday = contact["birthday"]

        if len(birthday) >= 5 and birthday[:5] == today:
            print_contacts(contact, i)
            found = True

    if not found:
            print("No birthday found.")


def show_statistics():

    header("STATISTICS CONTACTS")

    print(f"Total Contacts     : {total_contacts()}")
    print(f"Favorite Contacts  : {favorite_contacts()}")
    print(f"Emergency Contacts : {emergency_contacts()}")
    print(f"Gmail Accounts     : {gmail_count()}")
    print(f"Yahoo Accounts     : {yahoo_count()}")

    groups = {}

    for contact in contacts:

        group = contact["group"]

        if group in groups:
            groups[group] += 1
        else:
            groups[group] = 1

    print("\nGroups")

    for group, count in groups.items():
        print(f"  {group:<15} {count}")


def export_csv(filename="contacts.csv"):

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Name",
            "Phone",
            "Email",
            "Group",
            "Birthday",
            "Favorite",
            "Emergency"
        ])

        for contact in contacts:

            writer.writerow([
                contact["name"],
                contact["phone"],
                contact["email"],
                contact["group"],
                contact["birthday"],
                contact["favorite"],
                contact["emergency"]
            ])

    print(f"Exported to {filename}")


def import_csv(filename="contacts.csv"):

    if not os.path.exists(filename):
        print("CSV file not found.")
        return

    added = 0

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if phone_exists(row["Phone"]):
                continue

            if email_exists(row["Email"]):
                continue

            contact = make_contact(
                row["Name"],
                row["Phone"],
                row["Email"],
                row["Group"],
                row["Birthday"],
                row["Favorite"] == "True",
                row["Emergency"] == "True"
            )

            contacts.append(contact)
            added += 1

    save_contacts()

    print(f"{added} contacts imported.")


def toggle_favorite():

    header("TOGGLE FAVORITE")

    show_contacts()

    if not contacts:
        return

    try:
        number = int(input("Contact number: ")) - 1
    except ValueError:
        print("Invalid input.")
        return

    contact = find_contacts(number)

    if contact is None:
        print("Contact not found.")
        return

    contact["favorite"] = not contact["favorite"]

    save_contacts()

    print(
        f"{contact['name']} favorite = {contact['favorite']}"
    )


def toggle_emergency():

    header("TOGGLE EMERGENCY")

    show_contacts()

    if not contacts:
        return

    try:
        number = int(input("Contact number: ")) - 1
    except ValueError:
        print("Invalid input.")
        return

    contact = find_contacts(number)

    if contact is None:
        print("Contact not found.")
        return

    contact["emergency"] = not contact["emergency"]

    save_contacts()

    print(
        f"{contact['name']} emergency = {contact['emergency']}"
    )


def clear_contacts():

    header("CLEAR ALL CONTACTS")

    confirm = input(
        "Delete ALL contacts? (yes/no): "
    ).lower()

    if confirm != "yes":
        print("Cancelled.")
        return

    contacts.clear()

    save_contacts()

    print("All contacts removed.")


def search_by_group():

    header("SEARCH GROUP")

    group = input("Group: ").strip().lower()

    found = False

    for i, contact in enumerate(contacts, start=1):

        if contact["group"].lower() == group:
            print_contacts(contact, i)
            found = True

    if not found:
        print("No contacts in this group.")

