# Zadanie 5.2: suma liczb parzystych.

from functools import reduce

numbers = [2, 4, 6, 3, 7, 5]

# Najpierw filter zostawia liczby podzielne przez 2.
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

# Potem reduce laczy pozostale liczby operacja dodawania.
result = reduce(lambda x, y: x + y, even_numbers)
print(result)
