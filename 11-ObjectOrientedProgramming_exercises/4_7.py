# Klasa przechowująca zbiór liczb i obliczająca podstawowe statystyki
class Statistics:
    # Konstruktor tworzy pustą listę liczb
    def __init__(self):
        self.numbers = []

    # Dodaje podaną liczbę albo odczytuje ją z klawiatury
    def add_number(self, number=None):
        if number is None:
            number = float(input("Enter a number: "))
        self.numbers.append(number)

    # Wyświetla wszystkie zapisane liczby
    def display_numbers(self):
        print("Numbers:", *self.numbers)

    # Zwraca największą liczbę lub None dla pustej listy
    def maximum(self):
        if len(self.numbers) == 0:
            return None
        return max(self.numbers)

    # Zwraca najmniejszą liczbę lub None dla pustej listy
    def minimum(self):
        if len(self.numbers) == 0:
            return None
        return min(self.numbers)

    # Oblicza średnią arytmetyczną
    def mean(self):
        if len(self.numbers) == 0:
            return None
        return sum(self.numbers) / len(self.numbers)

    # Oblicza medianę dla parzystej lub nieparzystej liczby elementów
    def median(self):
        if len(self.numbers) == 0:
            return None

        sorted_numbers = sorted(self.numbers)
        middle = len(sorted_numbers) // 2
        if len(sorted_numbers) % 2 == 1:
            return sorted_numbers[middle]
        return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2

    # Wyświetla minimum, maksimum, średnią i medianę
    def print_statistics(self):
        if len(self.numbers) == 0:
            print("No numbers to calculate statistics")
        else:
            print("Minimum:", self.minimum())
            print("Maximum:", self.maximum())
            print("Mean:", self.mean())
            print("Median:", self.median())


def main():
    # Dodajemy liczby z treści zadania i wyświetlamy ich statystyki
    statistics = Statistics()
    for number in [12, 37, 6, 9, 17]:
        statistics.add_number(number)

    statistics.display_numbers()
    statistics.print_statistics()


if __name__ == "__main__":
    main()