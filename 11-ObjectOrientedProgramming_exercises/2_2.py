# Klasa opisująca utwór muzyczny
class Song:
    # Konstruktor zapisuje wykonawcę, tytuł, album i rok wydania
    def __init__(self, performer, title, album, year):
        self.performer = performer
        self.title = title
        self.album = album
        self.year = year

    # Metoda __str__ zwraca gotowy tekst do wyświetlenia przez print()
    def __str__(self):
        return f"Performer: {self.performer}\nTitle:     {self.title}\nAlbum:     {self.album}\nYear:      {self.year}"

# Tworzymy dwa obiekty piosenek
song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)

# Wyświetlamy dane obu piosenek
print(song1)
print()
print(song2)