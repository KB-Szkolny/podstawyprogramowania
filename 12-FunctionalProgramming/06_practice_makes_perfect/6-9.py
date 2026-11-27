# Zadanie 6.9: miasta z dodatnia temperatura.

temperatures = {
    "Krakow": 7,
    "Warszawa": -2,
    "Sopot": 4,
    "Koszalin": -1,
    "Opole": 3,
}

# Iteracja po slowniku filtruje klucze (nazwy miast), a lambda sprawdza wartosc.
positive_cities = list(
    filter(lambda city: temperatures[city] > 0, temperatures)
)

print("Cities with positive temperatures: " + " ".join(positive_cities))
