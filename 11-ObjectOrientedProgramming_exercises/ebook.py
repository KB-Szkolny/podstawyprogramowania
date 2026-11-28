# Klasa opisująca e-book
class Ebook:
    # Konstruktor zapisuje informacje o książce i ustawia pierwszą stronę
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        self.is_open = False

    # Otwiera książkę
    def open(self):
        self.is_open = True

    # Zamyka książkę
    def close(self):
        self.is_open = False

    # Przechodzi do następnej strony, jeśli książka jest otwarta
    def next_page(self):
        if not self.is_open:
            print("Book is closed")
        elif self.current_page < self.pages:
            self.current_page = self.current_page + 1
        else:
            print("This is the last page")

    # Przechodzi do poprzedniej strony, jeśli książka jest otwarta
    def previous_page(self):
        if not self.is_open:
            print("Book is closed")
        elif self.current_page > 1:
            self.current_page = self.current_page - 1
        else:
            print("This is the first page")

    # Wyświetla informacje o książce i aktualnie czytanej stronie
    def show_status(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.pages)
        if self.is_open:
            print("Current page:", self.current_page)
        else:
            print("Book is closed")