# Definiujemy klasę Student (szablon opisujący studenta)
class Student:
    # Konstruktor __init__ tworzy puste atrybuty dla każdego nowego studenta
    def __init__(self):
        self.name = ""      # Atrybut 1: imię studenta
        self.age = 0        # Atrybut 2: wiek studenta
        self.major = ""     # Atrybut 3: kierunek studiów

# Tworzymy trzy obiekty (trzech konkretnych studentów) na podstawie klasy Student
student1 = Student()
student2 = Student()
student3 = Student()

# Uzupełniamy dane pierwszego studenta
student1.name = "Paweł"
student1.age = 19
student1.major = "Informatyka"

# Uzupełniamy dane drugiego studenta
student2.name = "Oliwia"
student2.age = 21
student2.major = "Ekonomia"

# Uzupełniamy dane trzeciego studenta
student3.name = "Łukasz"
student3.age = 20
student3.major = "Prawo"

# Wyświetlamy dane wszystkich trzech studentów na ekranie
print(student1.name, student1.age, student1.major)
print(student2.name, student2.age, student2.major)
print(student3.name, student3.age, student3.major)