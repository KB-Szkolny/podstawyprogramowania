class Statistics:
    def __init__(self):
        # Lista będzie przechowywać wszystkie liczby przekazane do obiektu.
        self.numbers = []

    def add_number(self, number):
        # Dodajemy jedną liczbę do zestawu danych.
        self.numbers.append(number)

    def display_numbers(self):
        # Pokazujemy cały zestaw liczb.
        print("Liczby:", self.numbers)

    def minimum(self):
        # Funkcja min zwraca najmniejszą wartość z listy.
        return min(self.numbers)

    def maximum(self):
        # Funkcja max zwraca największą wartość z listy.
        return max(self.numbers)

    def mean(self):
        # Średnia arytmetyczna to suma liczb podzielona przez ich ilość.
        return sum(self.numbers) / len(self.numbers)

    def median(self):
        # Porządkujemy liczby, aby znaleźć środkową wartość.
        ordered_numbers = sorted(self.numbers)
        middle = len(ordered_numbers) // 2
        # Przy nieparzystej liczbie elementów mediana jest dokładnie w środku.
        if len(ordered_numbers) % 2 == 1:
            return ordered_numbers[middle]
        # Przy parzystej liczbie elementów uśredniamy dwie środkowe wartości.
        return (ordered_numbers[middle - 1] + ordered_numbers[middle]) / 2

    def display_statistics(self):
        # Wyświetlamy wyniki wszystkich obliczeń.
        print("Minimum:", self.minimum())
        print("Maximum:", self.maximum())
        print("Mean:", self.mean())
        print("Median:", self.median())
