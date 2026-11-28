# Klasa C przechowuje współrzędne punktów na płaszczyźnie
class C:
    # Konstruktor zapisuje listę punktów
    def __init__(self, points):
        self.points = points

    # Sprawdza, czy co najmniej n punktów leży w pierwszej ćwiartce
    def m(self, n):
        points_in_first_quadrant = 0
        for point in self.points:
            if point[0] > 0 and point[1] > 0:
                points_in_first_quadrant = points_in_first_quadrant + 1
        return points_in_first_quadrant >= n


# Sprawdzamy punkty podane w przykładzie
points = C([[2, 3], [1, 8], [-6, 4], [3, -7]])
print("At least 2 points:", points.m(2))
print("At least 3 points:", points.m(3))