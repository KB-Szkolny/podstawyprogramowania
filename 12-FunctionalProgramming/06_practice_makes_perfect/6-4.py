# Zadanie 6.4: trzecie potegi liczb od 1 do 20.

# range(1, 21) tworzy liczby 1, 2, ..., 20.
numbers = range(1, 21)

# map() i lambda przeksztalcaja kazda liczbe na jej szescian.
powers = list(map(lambda number: number ** 3, numbers))

print(powers)
