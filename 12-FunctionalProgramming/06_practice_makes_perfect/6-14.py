# Zadanie 6.14: procent butelek napelnionych niepoprawnie.

bottle_capacity = 500
tolerance_percent = 2
fillings = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

# Wyznaczamy dopuszczalne granice: pojemnosc +/- 2%.
tolerance = bottle_capacity * tolerance_percent / 100
minimum = bottle_capacity - tolerance
maximum = bottle_capacity + tolerance

# Funkcja wyzszego rzedu zwraca lambda sprawdzajaca jedna butelke.
def outside_tolerance(low, high):
    return lambda filling: filling < low or filling > high


# filter() wybiera butelki spoza przedzialu.
incorrect = list(filter(outside_tolerance(minimum, maximum), fillings))
incorrect_percent = len(incorrect) / len(fillings) * 100

print(f"Bottle capacity:    {bottle_capacity}ml")
print(f"Filling tolerance:  {tolerance_percent}%")
print("Filled bottles:     " + ",".join(map(str, fillings)))
print(f"Incorrectly filled: {incorrect_percent:.0f}%")
