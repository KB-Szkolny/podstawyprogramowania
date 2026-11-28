# Definiujemy klasę Student (szablon opisujący studenta)
class Student:
    # Konstruktor __init__ tworzy puste atrybuty dla każdego nowego studenta
    def __init__(self):
        self.name = ""      # Atrybut 1: imię studenta
        self.age = 0        # Atrybut 2: wiek studenta
        self.major = ""     # Atrybut 3: kierunek studiów

def main():
    # Tworzymy trzy obiekty (trzech konkretnych studentów) na podstawie klasy Student
    student1 = Student()
    student2 = Student()
    student3 = Student()
    # Uzupełniamy dane pierwszego studenta
    student1.name = "Dominic"
    student1.age = 19
    student1.major = "Computer Science"
    # Uzupełniamy dane drugiego studenta
    student2.name = "Olivia"
    student2.age = 21
    student2.major = "Economy"
    # Uzupełniamy dane trzeciego studenta
    student3.name = "Lucas"
    student3.age = 20
    student3.major = "Law"
    # Wyświetlamy dane wszystkich trzech studentów na ekranie
    print('LIST OF STUDENTS')
    print('================')
    print(f'{student1.name}, {student1.major}, {student1.age} years old')
    print(f'{student2.name}, {student2.major}, {student2.age} years old')
    print(f'{student3.name}, {student3.major}, {student3.age} years old')

if __name__ == "__main__":
    main()