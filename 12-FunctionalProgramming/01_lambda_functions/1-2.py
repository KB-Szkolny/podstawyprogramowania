# Zadanie 1.2: srednia arytmetyczna - funkcja lambda.

# Lambda jest krotkim, anonimowym odpowiednikiem malej funkcji.
mean = lambda x, y: (x + y) / 2

# Pobieramy dwie liczby calkowite z klawiatury.
number1 = int(input("Enter first integer: "))
number2 = int(input("Enter second integer: "))

# Wywolujemy funkcje lambda i wyswietlamy wynik.
result = mean(number1, number2)
print(f"The arithmetic mean of {number1} and {number2} is {result}")
