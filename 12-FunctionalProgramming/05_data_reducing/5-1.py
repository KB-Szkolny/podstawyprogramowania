# Zadanie 5.1: sumowanie liczb funkcja reduce i lambda.

from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Lambda laczy bieżącą sume z kolejnym elementem.
result = reduce(lambda x, y: x + y, numbers)
print(result)
