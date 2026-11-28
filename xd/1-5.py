# Klasa Book przechowuje informacje o książce.
class Book:
    def __init__(self):
        # Ustawiamy początkowe dane książki i stan czytania.
        self.title = ""
        self.author = ""
        self.pages = 0
        self.price = 0
        self.current_page = 1
        self.is_open = False

    def open(self):
        # Zmieniamy stan książki na otwartą.
        self.is_open = True

    def close(self):
        # Zmieniamy stan książki na zamkniętą.
        self.is_open = False

    def change_page(self, page):
        # Zapamiętujemy numer strony, którą aktualnie czytamy.
        self.current_page = page

    def display_info(self):
        # Wyświetlamy podstawowe informacje o książce.
        print("Tytuł:", self.title)
        print("Autor:", self.author)
        print("Liczba stron:", self.pages)
        print("Cena: PLN", self.price)
        # Informacja o stronie zależy od tego, czy książka jest otwarta.
        if self.is_open:
            print("Czytam stronę", self.current_page)
        else:
            print("Książka jest zamknięta")

# Tworzymy obiekt i uzupełniamy jego dane.
favourite_book = Book()
favourite_book.title = "Harry Potter and the Philosopher's Stone"
favourite_book.author = "J. K. Rowling"
favourite_book.pages = 223
favourite_book.price = 48

# Otwieramy książkę, przechodzimy na wybraną stronę i pokazujemy jej stan.
favourite_book.open()
favourite_book.change_page(15)
favourite_book.display_info()

# Po zakończeniu czytania zamykamy książkę.
favourite_book.close()
