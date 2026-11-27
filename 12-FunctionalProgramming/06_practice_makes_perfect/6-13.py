# Zadanie 6.13: wykres lacznej liczby medalow.
# Wykorzystana biblioteka: matplotlib (rysowanie wykresow).

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    print("Matplotlib is not installed. Install it with: pip install matplotlib")
    raise SystemExit

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7},
]

# map() tworzy nazwy krajow i laczne liczby medalow.
countries = list(map(lambda country: country["country"], medals))
total_medals = list(
    map(
        lambda country:
        country["gold"] + country["silver"] + country["bronze"],
        medals,
    )
)

plt.bar(countries, total_medals)
plt.title("Total Number of Medals")
plt.xlabel("Country")
plt.ylabel("Number of Medals")
plt.show()
