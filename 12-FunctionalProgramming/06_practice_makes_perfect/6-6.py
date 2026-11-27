# Zadanie 6.6: zamiana danych pracownikow na format NAZWISKO, Imie.

employees = [
    ("Smith", "Lucy"),
    ("Jones", "Janet"),
    ("Lee", "Jerry"),
    ("Jackson", "Peter"),
    ("Johnson", "Rick"),
    ("Lewis", "Terry"),
    ("Clarke", "Robin"),
]

# lambda bierze tuple (surname, name) i zapisuje wynik z wielkim nazwiskiem.
formatted_employees = list(
    map(lambda employee: f"{employee[0].upper()}, {employee[1]}", employees)
)

for employee in formatted_employees:
    print(employee)
