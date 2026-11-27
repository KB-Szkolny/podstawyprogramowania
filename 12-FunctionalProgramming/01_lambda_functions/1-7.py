# Zadanie 1.7: sprawdzenie parzystosci liczby.

# Modulo zwraca reszte z dzielenia; reszta zero oznacza liczbe parzysta.
is_even = lambda number: number % 2 == 0

# Testujemy przykladami, aby pokazac wynik True albo False.
for number in [10, 9]:
    print(f"{number} is even: {is_even(number)}")
