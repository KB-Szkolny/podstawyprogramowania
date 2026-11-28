# Klasa Song przechowuje informacje o utworze.
class Song:
    def __init__(self):
        # Obiekt przechowuje podstawowe informacje o jednym utworze.
        self.artist = ""
        self.title = ""
        self.album = ""
        self.year = 0

    def __str__(self):
        # Ta metoda określa, jaki tekst zobaczymy po użyciu print() na obiekcie.
        return ("Wykonawca: " + self.artist + "\n"
                + "Tytuł:     " + self.title + "\n"
                + "Album:     " + self.album + "\n"
                + "Rok:       " + str(self.year))

# Uzupełniamy dane pierwszego utworu.
song1 = Song()
song1.artist = "Ed Sheeran"
song1.title = "Hearts Don't Break Around Here"
song1.album = "Divide"
song1.year = 2017

# Drugi utwór jest osobnym obiektem z własnymi wartościami.
song2 = Song()
song2.artist = "Queen"
song2.title = "Bohemian Rhapsody"
song2.album = "A Night at the Opera"
song2.year = 1975

# print() automatycznie korzysta z metody __str__ klasy Song.
print(song1)
print()
print(song2)
