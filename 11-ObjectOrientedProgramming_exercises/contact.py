# Klasa opisująca pojedynczy kontakt
class Contact:
    # Konstruktor zapisuje imię i nazwisko, adres e-mail oraz numer telefonu
    def __init__(self, name, email, telephone):
        self.name = name
        self.email = email
        self.telephone = telephone