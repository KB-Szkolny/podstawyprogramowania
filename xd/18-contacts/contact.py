class Contact:
    def __init__(self):
        # Kontakt przechowuje imię i nazwisko, adres e-mail oraz numer telefonu.
        self.name = ""
        self.email = ""
        self.telephone = ""

    def display(self):
        # Wyświetlamy komplet informacji zapisanych w tym kontakcie.
        print(self.name, self.email, self.telephone)
