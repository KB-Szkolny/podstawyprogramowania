# Zadanie 3.2: liczba liter w kazdym slowie.

sentence = "I completely agree with you"

# split() zamienia zdanie na liste slow.
# map() i lambda obliczaja dlugosc kazdego slowa.
words = sentence.split()
result = list(map(lambda word: len(word), words))

print(f"Text: {sentence}")
print(f"No. of letters in words: {result}")
