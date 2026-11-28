class Ebook:
    def __init__(self):
        # Obiekt przechowuje opis książki, aktualną stronę i stan otwarcia.
        self.title = ""
        self.author = ""
        self.number_of_pages = 0
        self.current_page = 1
        self.is_open = False

    def open(self):
        # Umożliwiamy przechodzenie między stronami.
        self.is_open = True

    def close(self):
        # Zamykanie książki blokuje przechodzenie między stronami.
        self.is_open = False

    def next_page(self):
        # Nie zmieniamy strony, jeśli książka jest zamknięta.
        if not self.is_open:
            print("The book is closed.")
        # Nie wychodzimy poza ostatnią stronę książki.
        elif self.current_page < self.number_of_pages:
            self.current_page = self.current_page + 1

    def previous_page(self):
        # Poprzednią stronę można wybrać tylko w otwartej książce.
        if not self.is_open:
            print("The book is closed.")
        # Strona 1 jest pierwszą stroną, więc nie cofamy się dalej.
        elif self.current_page > 1:
            self.current_page = self.current_page - 1

    def display_status(self):
        # Wyświetlamy opis książki oraz bieżący stan czytania.
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.number_of_pages)
        print("Current page:", self.current_page)
        print("Open:", self.is_open)
