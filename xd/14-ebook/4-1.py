# Importujemy klasę książki elektronicznej z osobnego modułu.
from ebook import Ebook

# Tworzymy książkę i uzupełniamy jej opis oraz liczbę stron.
book = Ebook()
book.title = "Clean Code"
book.author = "Robert C. Martin"
book.number_of_pages = 464

# Otwieramy książkę i przechodzimy przez kilka stron.
book.open()
book.display_status()
book.next_page()
book.next_page()
book.next_page()
book.display_status()

# Po zamknięciu próba przejścia dalej wyświetli informację o stanie książki.
book.close()
book.next_page()
