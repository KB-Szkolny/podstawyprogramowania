# Klasa SocialMediaProfile przechowuje dane profilu i jego wpisy.
class SocialMediaProfile:
    def __init__(self):
        # Profil ma nazwę użytkownika oraz listę wpisów dodanych w kolejności.
        self.username = ""
        self.posts = []

    def add_post(self, content):
        # Nowy wpis trafia na koniec listy, więc zachowujemy kolejność publikacji.
        self.posts.append(content)

    def display_timeline(self):
        # Numerujemy wpisy od 1, aby otrzymać czytelną oś czasu.
        print(self.username, "- wpisy:")
        for number, post in enumerate(self.posts, start=1):
            print(number, post)

# Tworzymy profil, ustawiamy nazwę użytkownika i dodajemy przykładowe wpisy.
profile = SocialMediaProfile()
profile.username = "johndoe"
profile.add_post("Hello, world!")
profile.add_post("Had a great day at the park!")
profile.add_post("What's up, Natalie? How are you?")

# Wyświetlamy wszystkie wpisy w kolejności ich dodania.
profile.display_timeline()
