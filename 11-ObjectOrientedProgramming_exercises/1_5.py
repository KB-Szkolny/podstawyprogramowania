# Klasa opisująca książkę wraz z jej ceną i stanem otwarcia
class Book:
    # Konstruktor zapisuje dane książki i ustawia ją domyślnie jako zamkniętą na 1. stronie
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price          # Dodany atrybut przechowujący cenę
        self.current_page = 1
        self.is_open = False

    # Otwiera książkę (zmienia stan na True)
    def open(self):
        self.is_open = True

    # Zamyka książkę (zmienia stan na False)
    def close(self):
        self.is_open = False

    # Zmienia numer aktualnie czytanej strony
    def change_page(self, page):
        self.current_page = page

    # Wyświetla dane książki oraz informację, czy jest aktualnie otwarta
    def display_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.pages)
        print("Price:", self.price)
        if self.is_open:            # Sprawdzamy, czy książka jest otwarta
            print("Reading page:", self.current_page)
        else:
            print("Book is closed")

# Tworzymy książkę z ceną 48, otwieramy ją, ustawiamy stronę 15 i wyświetlamy dane
favourite_book = Book("Harry Potter", "J. K. Rowling", 223, 48)
favourite_book.open()
favourite_book.change_page(15)
favourite_book.display_info()
favourite_book.close()