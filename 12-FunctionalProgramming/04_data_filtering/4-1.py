# Zadanie 4.1: pracownicy, ktorzy maja nazwisko zaczynajace sie od J.

employees = [
    "SMITH Lucy",
    "JONES Janet",
    "LEE Jerry",
    "JACKSON Peter",
    "JOHNSON Rick",
    "LEWIS Terry",
    "CLARKE Robin",
]

# Pierwszy znak calego napisu to pierwsza litera nazwiska.
emp_j = list(filter(lambda employee: employee[0] == "J", employees))

# Wyswietlamy tylko elementy, dla ktorych warunek lambda byl prawdziwy.
for employee in emp_j:
    print(employee)
