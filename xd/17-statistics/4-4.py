# Importujemy klasę, która przechowuje liczby i oblicza ich statystyki.
from statistics import Statistics

# Tworzymy pusty zestaw danych, do którego będziemy dodawać liczby.
stats = Statistics()

# Próbujemy pobrać liczbę wartości i same wartości od użytkownika.
try:
    count = int(input("How many numbers to add? "))
    if count <= 0:
        raise ValueError
    for i in range(count):
        number = int(input("Number " + str(i + 1) + ": "))
        stats.add_number(number)
except (EOFError, ValueError):
    # Przy braku wejścia lub niepoprawnej liczbie korzystamy z przykładowych danych.
    for number in [12, 37, 6, 9, 17]:
        stats.add_number(number)

# Wyświetlamy zebrane liczby oraz obliczone dla nich wartości.
stats.display_numbers()
stats.display_statistics()
