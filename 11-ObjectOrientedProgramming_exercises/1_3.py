# Klasa opisująca przejazd taksówką
class TaxiRide:
    # Konstruktor ustawia stawkę za kilometr, a dystans i opłatę zeruje
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km
        self.distance = 0
        self.fare = 0

    # Zapisuje przejechany dystans i wylicza całkowitą opłatę za kurs
    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km    # Mnożymy kilometry przez stawkę

    # Drukuje paragon z zapisanymi danymi przejazdu
    def print_receipt(self):
        print("Distance:", self.distance)
        print("Rate:", self.rate_per_km)
        print("Fare:", self.fare)

# Tworzymy pierwszy przejazd (2 zł/km), liczymy opłatę dla 10 km i drukujemy paragon
ride1 = TaxiRide(2)
ride1.calculate_fare(10)
ride1.print_receipt()

# Tworzymy drugi przejazd (3 zł/km), liczymy opłatę dla 15 km i drukujemy paragon
ride2 = TaxiRide(3)
ride2.calculate_fare(15)
ride2.print_receipt()