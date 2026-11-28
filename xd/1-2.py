# Klasa Square opisuje kwadrat.
class Square:
    def __init__(self):
        # Długość boku ustawiamy później dla konkretnego kwadratu.
        self.a = 0

    def area(self):
        # Pole kwadratu to długość boku pomnożona przez siebie.
        return self.a * self.a

    def perimeter(self):
        # Kwadrat ma cztery równe boki, więc obwód to 4 * a.
        return 4 * self.a

# Tworzymy dwa niezależne kwadraty i przypisujemy im różne długości boków.
square1 = Square()
square2 = Square()

square1.a = 4
square2.a = 6

# Dla pierwszego kwadratu wyświetlamy bok, pole i obwód.
print("Kwadrat o boku", square1.a)
print("Pole:", square1.area())
print("Obwód:", square1.perimeter())

# Te same obliczenia wykonujemy dla drugiego kwadratu.
print("Kwadrat o boku", square2.a)
print("Pole:", square2.area())
print("Obwód:", square2.perimeter())
