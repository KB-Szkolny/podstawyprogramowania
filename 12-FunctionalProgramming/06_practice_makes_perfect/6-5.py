# Zadanie 6.5: liczby podzielne jednoczesnie przez 2 i 3.

numbers = range(1, 21)

# Warunek and wymaga spelnienia obu reszt z dzielenia.
selected = list(
    filter(lambda number: number % 2 == 0 and number % 3 == 0, numbers)
)

print(selected)
