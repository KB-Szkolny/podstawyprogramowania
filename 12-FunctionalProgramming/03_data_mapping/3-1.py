# Zadanie 3.1: przeliczanie transakcji EUR na PLN.

transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# Lambda mnozy kazda kwote przez kurs 4.5.
# round() ogranicza wynik do dwoch miejsc po przecinku.
transactions_in_pln = list(
    map(lambda amount: round(amount * 4.5, 2), transactions_in_eur)
)

# Wyswietlamy kazda przekonwertowana kwote.
for amount in transactions_in_pln:
    print(f"{amount:.2f}")
