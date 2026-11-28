# Klasa TaxiRide przechowuje dane jednego przejazdu.
class TaxiRide:
    def __init__(self):
        # Każdy przejazd przechowuje własną stawkę, trasę i obliczoną opłatę.
        self.rate_per_km = 0
        self.distance = 0
        self.fare = 0

    def calculate_fare(self, distance):
        # Zapamiętujemy długość trasy i obliczamy koszt przejazdu.
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    def print_receipt(self):
        # Pokazujemy dane potrzebne do sprawdzenia, skąd wzięła się opłata.
        print("Taxi Ride Receipt")
        print("Distance:", self.distance, "km")
        print("Rate:", self.rate_per_km, "EUR per km")
        print("Fare:", self.fare, "EUR")
        print()

# Tworzymy dwa przejazdy z różnymi stawkami za kilometr.
ride1 = TaxiRide()
ride2 = TaxiRide()

ride1.rate_per_km = 2
ride2.rate_per_km = 3

# Obliczamy opłatę dla każdej trasy osobno.
ride1.calculate_fare(12)
ride2.calculate_fare(7)

# Drukujemy dwa niezależne rachunki.
ride1.print_receipt()
ride2.print_receipt()
