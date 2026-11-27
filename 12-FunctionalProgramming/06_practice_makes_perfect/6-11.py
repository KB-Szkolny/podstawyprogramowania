# Zadanie 6.11: uczniowie z wynikiem od 50 do 70 punktow.

test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52},
]

# Lambda sprawdza dwa warunki jednoczesnie: wynik >=50 i <=70.
selected_students = list(
    filter(
        lambda student: 50 <= student["result"] <= 70,
        test_results,
    )
)

for student in selected_students:
    print(f"{student['name']}: {student['result']}")
