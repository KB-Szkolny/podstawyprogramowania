class TV:
    # Konstruktor ustawia początkowy stan telewizora
    def __init__(self):
        self.is_on = False
        self.channel = 1
        self.channels = []
        self.volume = 0

    # Włącza telewizor
    def turn_on(self):
        self.is_on = True

    # Wyłącza telewizor
    def turn_off(self):
        self.is_on = False

    # Ustawia numer kanału
    def set_channel(self, channel):
        self.channel = channel

    # Ustawia listę dostępnych stacji
    def set_channels(self, channels):
        self.channels = channels.copy()

    # Wyświetla dostępne stacje
    def show_channels(self):
        for channel in self.channels:
            print(channel)

    # Zwiększa głośność, nie przekraczając wartości 10
    def volume_up(self):
        if self.volume < 10:
            self.volume += 1

    # Zmniejsza głośność, nie schodząc poniżej wartości 0
    def volume_down(self):
        if self.volume > 0:
            self.volume -= 1

    # Wyświetla aktualny stan telewizora
    def show_status(self):
        if self.is_on:
            print("TV is on")
            if 1 <= self.channel <= len(self.channels):
                print(f"Channel: {self.channel} - {self.channels[self.channel - 1]}")
            else:
                print(f"Channel: {self.channel}")
            print(f"Volume: {self.volume}")
        else:
            print("TV is off")