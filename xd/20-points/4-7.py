# Importujemy klasę przechowującą punkty i sprawdzającą ich położenie.
from c import C

# Przechowujemy przykładowe punkty na płaszczyźnie.
points = C()
points.points = [[2, 3], [1, 8], [-6, 4], [3, -7]]

# Sprawdzamy, czy w pierwszej ćwiartce leży co najmniej 2, a potem 3 punkty.
print(points.m(2))
print(points.m(3))
