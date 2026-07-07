import contact

def menu():

    while True:

        print("\n" + "=" * 50)
        print("          CONTACT BOOK")
        print("=" * 50)

        print("1.  Show Contacts")
        print("2.  Add Contact")
        print("3.  Edit Contact")
        print("4.  Delete Contact")
        print("5.  Undo Delete")
        print("6.  Search Contact")
        print("7.  Search by Group")
        print("8.  Sort Contacts")
        print("9.  Show Favorites")
        print("10. Toggle Favorite")
        print("11. Show Emergency Contacts")
        print("12. Toggle Emergency Contact")
        print("13. Today's Birthdays")
        print("14. Statistics")
        print("15. Export CSV")
        print("16. Import CSV")
        print("17. Backup Contacts")
        print("18. Restore Backup")
        print("19. Change Password")
        print("20. Clear All Contacts")
        print("21. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            contact.show_contacts()

        elif choice == "2":
            contact.add_contact()

        elif choice == "3":
            contact.edit_contact()

        elif choice == "4":
            contact.delete_contact()

        elif choice == "5":
            contact.undo_delete()

        elif choice == "6":
            contact.search_contact()

        elif choice == "7":
            contact.search_by_group()

        elif choice == "8":
            contact.sort_contacts()

        elif choice == "9":
            contact.show_favorites()

        elif choice == "10":
            contact.toggle_favorite()

        elif choice == "11":
            contact.show_emergency_contacts()

        elif choice == "12":
            contact.toggle_emergency()

        elif choice == "13":
            contact.show_birthdays()

        elif choice == "14":
            contact.show_statistics()

        elif choice == "15":
            contact.export_csv()

        elif choice == "16":
            contact.import_csv()

        elif choice == "17":
            contact.backup_contacts()

        elif choice == "18":
            contact.restore_backup()

        elif choice == "19":
            contact.change_password()

        elif choice == "20":
            contact.clear_contacts()

        elif choice == "21":
            print("\nThank you for using Contact Book!")
            break

        else:
            print("\nInvalid option.")

        contact.pause()


def main():

    print("=" * 50)
    print("      Welcome to Contact Book")
    print("=" * 50)

    if contact.login():
        menu()
    else:
        print("\nToo many incorrect password attempts.")


if __name__ == "__main__":
    main()