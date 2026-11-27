# Zadanie 3.3: laczna wartosc towarow w magazynie.

stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

# Lambda bierze ilosc (index 0) i cene (index 1) z jednej pary.
# map() tworzy wartosci wszystkich pozycji, a sum() je dodaje.
values = list(map(lambda item: item[0] * item[1], stock))
total = sum(values)

print(f"Products in stock: {stock}")
print(f"Total value: {total:.2f}")
