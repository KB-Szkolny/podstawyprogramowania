# Zadanie 6.8: wyniki uczniow dla kilku progow punktowych.

def min_pts(limit):
    # Zwracamy lambda okreslajaca, czy wynik jest wystarczający.
    return lambda points: points >= limit


results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

# Sprawdzamy kazdy z wymaganych progow osobno.
for limit in [70, 40, 30]:
    passing_results = list(filter(min_pts(limit), results))
    print(f"Min {limit} pts: {passing_results}")
