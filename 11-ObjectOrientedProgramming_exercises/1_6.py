# Klasa opisująca smartfon (3 stany/atrybuty i 3 zachowania/metody)
class Phone:
    # Konstruktor ustawia markę, poziom baterii oraz stan wyłączenia (False)
    def __init__(self, brand, battery):
        self.brand = brand                  # Stan 1: marka telefonu
        self.battery = battery              # Stan 2: poziom baterii w %
        self.is_on = False                  # Stan 3: czy telefon jest włączony

    # Zachowanie 1: włącza telefon
    def turn_on(self):
        self.is_on = True

    # Zachowanie 2: ładuje baterię do 100%
    def charge(self):
        self.battery = 100

    # Zachowanie 3: zużywa 10% baterii podczas korzystania z telefonu
    def use_battery(self):
        self.battery = self.battery - 10

# Tworzymy obiekt telefonu Samsung z baterią 50% i wywołujemy jego metody
my_phone = Phone("Samsung", 50)
my_phone.turn_on()
my_phone.use_battery()
my_phone.charge()

# Wyświetlamy końcowe właściwości telefonu
print(my_phone.brand, my_phone.battery, my_phone.is_on)