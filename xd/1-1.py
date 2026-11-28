# Definiujemy klasę Student, czyli szablon opisujący studenta.
class Student:
    def __init__(self):
        # Atrybuty zaczynają od pustych wartości i będą uzupełnione dla konkretnego studenta.
        self.name = ""
        self.age = 0
        self.major = ""

# Każde wywołanie Student() tworzy osobny obiekt z własnymi danymi.
student1 = Student()
student2 = Student()
student3 = Student()

# Uzupełniamy informacje o pierwszym studencie.
student1.name = "Paweł"
student1.age = 19
student1.major = "Informatyka"

# Drugi obiekt przechowuje dane innej osoby.
student2.name = "Oliwia"
student2.age = 21
student2.major = "Ekonomia"

# Dane trzeciego studenta również są niezależne od pozostałych obiektów.
student3.name = "Łukasz"
student3.age = 20
student3.major = "Prawo"

# Wyświetlamy imię, wiek i kierunek każdego studenta.
print(student1.name, student1.age, student1.major)
print(student2.name, student2.age, student2.major)
print(student3.name, student3.age, student3.major)
