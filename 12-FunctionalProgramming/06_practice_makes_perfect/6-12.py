# Zadanie 6.12: kraje z co najmniej 10 medalami.

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7},
]

# Lambda sumuje trzy rodzaje medalow i sprawdza granice 10.
countries = list(
    filter(
        lambda country: country["gold"]
        + country["silver"]
        + country["bronze"]
        >= 10,
        medals,
    )
)

print("COUNTRIES WITH AT LEAST 10 MEDALS")
for country in countries:
    print(
        f"{country['country']}: "
        f"{country['gold']},{country['silver']},{country['bronze']}"
    )
