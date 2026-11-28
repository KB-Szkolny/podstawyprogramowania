class TV:
    def __init__(self):
        # Telewizor przechowuje stan zasilania oraz aktualny numer kanału.
        self.is_on = False
        self.channel_no = 1

    def turn_on(self):
        # Ustawiamy stan zasilania na włączony.
        self.is_on = True

    def turn_off(self):
        # Ustawiamy stan zasilania na wyłączony.
        self.is_on = False

    def set_channel(self, new_channel_no):
        # Zapamiętujemy numer kanału wybrany przez użytkownika.
        self.channel_no = new_channel_no

    def show_status(self):
        # Wyświetlamy kanał tylko wtedy, gdy telewizor jest włączony.
        if self.is_on:
            print("TV is on, channel", self.channel_no)
        else:
            print("TV is off")
