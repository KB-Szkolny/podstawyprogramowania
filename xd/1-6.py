# Klasa Phone opisuje prosty smartfon.
class Phone:
    def __init__(self):
        # Nowy telefon jest wyłączony i ma początkowy poziom baterii równy zero.
        self.brand = ""
        self.battery_level = 0
        self.is_on = False

    def turn_on(self):
        # Włączamy telefon i informujemy o zmianie stanu.
        self.is_on = True
        print("Telefon jest włączony.")

    def turn_off(self):
        # Wyłączamy telefon i informujemy o zmianie stanu.
        self.is_on = False
        print("Telefon jest wyłączony.")

    def charge(self, amount):
        # Ograniczamy baterię do 100%, aby nie przekroczyć jej maksymalnej pojemności.
        self.battery_level = min(100, self.battery_level + amount)
        print("Poziom baterii:", self.battery_level, "%")

    def display_properties(self):
        # Pokazujemy aktualne dane telefonu, w tym jego stan i poziom baterii.
        print("Marka:", self.brand)
        print("Bateria:", self.battery_level, "%")
        print("Włączony:", self.is_on)

# Tworzymy telefon i ustawiamy jego markę oraz początkowy poziom baterii.
phone = Phone()
phone.brand = "Samsung"
phone.battery_level = 40

# Sprawdzamy podstawowe działania: włączanie, ładowanie i wyświetlanie danych.
phone.turn_on()
phone.charge(25)
phone.display_properties()
phone.turn_off()
