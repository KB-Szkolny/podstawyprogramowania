# Klasa reprezentująca profil użytkownika w mediach społecznościowych
class SocialMedia:
    # Konstruktor zapisuje nazwę użytkownika i tworzy pustą listę postów
    def __init__(self, username):
        self.username = username
        self.posts = []

    # Dodaje treść nowego posta na koniec listy
    def add_post(self, content):
        self.posts.append(content)

    # Wyświetla nazwę użytkownika oraz ponumerowaną listę wszystkich postów
    def display_timeline(self):
        print(self.username)
        number = 1                          # Licznik do numerowania postów od 1
        for post in self.posts:             # Pętla przechodzi po każdym poście z listy
            print(number, post)
            number = number + 1             # Zwiększamy numer dla kolejnego posta

# Tworzymy profil użytkownika 'johndoe' i dodajemy trzy posty
user = SocialMedia("johndoe")
user.add_post("Hello, world!")
user.add_post("Had a great day at the park!")
user.add_post("What's up, Natalie? How are you?")

# Wyświetlamy tablicę użytkownika
user.display_timeline()