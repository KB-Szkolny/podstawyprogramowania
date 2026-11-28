class C:
    def __init__(self):
        # Każdy punkt będzie zapisany jako para współrzędnych [x, y].
        self.points = []

    def m(self, n):
        # Zliczamy punkty, których obie współrzędne są dodatnie.
        count = 0
        for point in self.points:
            if point[0] > 0 and point[1] > 0:
                count = count + 1
        # Wynikiem jest informacja, czy liczba takich punktów wynosi co najmniej n.
        return count >= n
