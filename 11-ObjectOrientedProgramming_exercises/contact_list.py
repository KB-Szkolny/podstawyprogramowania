# Klasa przechowująca kontakty w telefonie
class Contact_List:
    # Konstruktor tworzy pustą listę kontaktów
    def __init__(self):
        self.contacts = []

    # Dodaje kontakt do listy
    def add_contact(self, contact):
        self.contacts.append(contact)

    # Wyświetla wszystkie kontakty z numerami porządkowymi
    def display_contacts(self):
        print("Contact list:")
        for number, contact in enumerate(self.contacts, start=1):
            print(f"{number}. {contact.name}, {contact.email}, {contact.telephone}")