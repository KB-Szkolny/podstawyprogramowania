# Zadanie 2.2: sortowanie nazw po liczbie liter.

names = [
    "James",
    "Emily",
    "William",
    "Olivia",
    "Benjamin",
    "Sophia",
    "Henry",
]

# key=lambda name: len(name) okresla kryterium porownania.
# sorted() tworzy nowa liste i nie zmienia zmiennej names.
sorted_names = sorted(names, key=lambda name: len(name))

print("Unsorted list:")
for name in names:
    print(name)

print("\nSorted list:")
for name in sorted_names:
    print(name)
