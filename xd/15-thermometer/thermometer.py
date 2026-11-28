import random

class Thermometer:
    def __init__(self):
        # Przed pomiarem termometr jest wyłączony i nie ma zapisanej temperatury.
        self.is_on = False
        self.temperature = None

    def turn_on(self):
        # Włączamy urządzenie, aby można było wykonać pomiar.
        self.is_on = True

    def turn_off(self):
        # Wyłączamy termometr.
        self.is_on = False

    def measure(self):
        # Pomiar jest możliwy tylko wtedy, gdy termometr jest włączony.
        if not self.is_on:
            print("Thermometer is off.")
        else:
            # Losujemy wartość w dziesiątych częściach stopnia w zakresie 34,0-42,0°C.
            tenths = random.randint(340, 420)
            self.temperature = tenths / 10

    def display_temperature(self):
        # Najpierw sprawdzamy, czy pomiar w ogóle może zostać wyświetlony.
        if not self.is_on:
            print("Thermometer is off.")
        elif self.temperature is None:
            print("No measurement.")
        else:
            # Dodajemy ostrzeżenie zależnie od zmierzonej temperatury.
            message = ""
            if self.temperature >= 41:
                message = " (CRITICAL TEMPERATURE!!)"
            elif self.temperature >= 37:
                message = " (fever)"
            print(f"Temperature: {self.temperature:.1f}C{message}")
