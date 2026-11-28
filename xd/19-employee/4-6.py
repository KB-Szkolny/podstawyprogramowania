# Importujemy klasę pracownika z modułu pomocniczego.
from c import C

# Tworzymy pracownika niepełnoletniego i uzupełniamy jego dane.
employee1 = C()
employee1.name = "Anna"
employee1.surname = "May"
employee1.age = 17
employee1.seniority = 7

# Drugi obiekt przechowuje dane dorosłego pracownika.
employee2 = C()
employee2.name = "George"
employee2.surname = "Brown"
employee2.age = 21
employee2.seniority = 4

# print() wywołuje metodę __str__ i pokazuje skrócony zapis obu pracowników.
print(employee1)
print(employee2)
