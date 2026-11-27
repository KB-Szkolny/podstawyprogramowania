# Klasa Square opisuje kwadrat
class Square:
    # Konstruktor zapisuje długość boku 'a' przekazaną przy tworzeniu kwadratu
    def __init__(self, a):
        self.a = a

    # Metoda obliczająca i zwracająca pole kwadratu (bok * bok)
    def area(self):
        return self.a * self.a

    # Metoda obliczająca i zwracająca obwód kwadratu (4 * bok)
    def perimeter(self):
        return 4 * self.a

# Tworzymy dwa obiekty klasy Square o bokach 4 oraz 6
square1 = Square(4)
square2 = Square(6)

# Wyświetlamy pole i obwód pierwszego kwadratu
print("Square with side 4:")
print("Area is", square1.area(), "Perimeter is", square1.perimeter())

# Wyświetlamy pole i obwód drugiego kwadratu
print("Square with side 6:")
print("Area is", square2.area(), "Perimeter is", square2.perimeter())