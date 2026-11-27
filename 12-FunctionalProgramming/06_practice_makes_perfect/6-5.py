# Zadanie 6.5: liczby podzielne jednoczesnie przez 2 i 3.

# range() tworzy ciag liczb od 1 do 20.
numbers = range(1, 21)

# filter() sprawdza kazdy element i pozostawia tylko liczby,
# ktore spelniaja warunek podzielnosci jednoczesnie przez 2 i 3.
selected = list(
    filter(lambda number: number % 2 == 0 and number % 3 == 0, numbers)
)

# Wyswietlenie wynikowej listy.
print(selected)
