# Zadanie 6.10: wykres slupkowy temperatur.
# Wykorzystana biblioteka: matplotlib (rysowanie wykresow).

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    print("Matplotlib is not installed. Install it with: pip install matplotlib")
    raise SystemExit

temperatures = {
    "Krakow": 7,
    "Warszawa": -2,
    "Sopot": 4,
    "Koszalin": -1,
    "Opole": 3,
}

# map() tworzy dwie tablice danych dla osi wykresu.
cities = list(map(lambda item: item[0], temperatures.items()))
values = list(map(lambda item: item[1], temperatures.items()))

# Tworzymy wykres i opisujemy jego elementy.
plt.bar(cities, values)
plt.title("Temperatures in Polish Cities")
plt.xlabel("City")
plt.ylabel("Temperature (C)")
plt.show()
