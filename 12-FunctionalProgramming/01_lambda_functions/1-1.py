# Zadanie 1.1: srednia arytmetyczna - funkcja zwykla.

# Definiujemy funkcje, ktora oblicza srednia dwoch liczb.
def mean(x, y):
    return (x + y) / 2


# Pobieramy dwie liczby calkowite z klawiatury.
number1 = int(input("Enter first integer: "))
number2 = int(input("Enter second integer: "))

# Przekazujemy liczby do funkcji i zapisujemy wynik.
result = mean(number1, number2)

# Wyswietlamy wynik w czytelnej formie.
print(f"The arithmetic mean of {number1} and {number2} is {result}")
