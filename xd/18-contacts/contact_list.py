class ContactList:
    def __init__(self):
        # Lista jest pusta na początku i będzie zawierać obiekty Contact.
        self.contacts = []

    def add(self, contact):
        # Dodajemy otrzymany kontakt na koniec listy.
        self.contacts.append(contact)

    def display(self):
        # Przechodzimy po wszystkich kontaktach i prosimy każdy o wyświetlenie danych.
        print("Contact list:")
        for contact in self.contacts:
            contact.display()
