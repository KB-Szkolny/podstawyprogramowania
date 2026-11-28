# Klasa C opisuje sektory stadionu i liczbę kibiców w każdym z nich
class C:
    # Konstruktor zapisuje słownik sektorów i liczby kibiców
    def __init__(self, sectors):
        self.sectors = sectors

    # Ustawia liczbę kibiców w sektorze lub dodaje nowy sektor
    def m1(self, sector, number):
        self.sectors[sector] = number

    # Zwraca łączną liczbę kibiców w wymienionych sektorach
    def m2(self, sectors):
        total = 0
        for sector in sectors:
            total = total + self.sectors.get(sector, 0)
        return total


# Zmieniamy liczbę kibiców w sektorze G i sprawdzamy sumy
stadium = C({"A": 120, "D": 150, "G": 90, "K": 110})
stadium.m1("G", 130)
print("Fans in sectors GD:", stadium.m2("GD"))
print("Fans in sectors KEJ:", stadium.m2("KEJ"))