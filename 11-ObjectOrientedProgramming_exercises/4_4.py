from ebook import Ebook


def main():
    # Tworzymy e-book, otwieramy go i wyświetlamy jego stan
    book = Ebook("The Hobbit", "J. R. R. Tolkien", 310)
    book.open()
    book.show_status()

    # Czytamy kilka stron i ponownie sprawdzamy aktualną stronę
    book.next_page()
    book.next_page()
    book.next_page()
    book.show_status()

    # Po zamknięciu książki nie można przejść do następnej strony
    book.close()
    book.next_page()
    book.next_page()
    book.next_page()
    book.next_page()
    book.next_page()


if __name__ == "__main__":
    main()