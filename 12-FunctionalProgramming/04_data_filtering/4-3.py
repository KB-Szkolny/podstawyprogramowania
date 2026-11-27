# Zadanie 4.3: srednia ocen bez oceny 2.0.

# Elementy 2.0 sa traktowane jako oceny negatywne.
grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# filter() usuwa oceny rowne 2.0.
positive_grades = list(filter(lambda grade: grade != 2.0, grades))

# srednia = suma ocen / liczba ocen.
average = sum(positive_grades) / len(positive_grades)
print(f"Arithmetic mean for grades <> 2.0 is {average:.2f}")
