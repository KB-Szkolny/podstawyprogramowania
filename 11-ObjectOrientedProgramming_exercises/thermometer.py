import random


# Klasa opisująca termometr medyczny
class Thermometer:
    # Konstruktor ustawia termometr jako wyłączony i bez pomiaru
    def __init__(self):
        self.is_on = False
        self.temperature = None

    # Włącza termometr
    def turn_on(self):
        self.is_on = True

    # Wyłącza termometr
    def turn_off(self):
        self.is_on = False

    # Mierzy temperaturę w zakresie od 34.0 do 42.0 stopni
    def measure_temperature(self):
        if self.is_on:
            self.temperature = random.randint(340, 420) / 10
        else:
            print("Thermometer is off")

    # Wyświetla zmierzoną temperaturę i odpowiednie komunikaty
    def show_temperature(self):
        if not self.is_on:
            print("Thermometer is off")
        elif self.temperature is None:
            print("Temperature has not been measured")
        else:
            message = ""
            if self.temperature >= 37.0:
                message = " (fever)"
            print(f"Temperature: {self.temperature:.1f}C{message}")
            if self.temperature >= 41.0:
                print("CRITICAL TEMPERATURE!!")