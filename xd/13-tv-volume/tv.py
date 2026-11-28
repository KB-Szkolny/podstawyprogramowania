class TV:
    def __init__(self):
        # Telewizor przechowuje stan, kanały oraz głośność w zakresie od 0 do 10.
        self.is_on = False
        self.channel_no = 1
        self.channels = []
        self.volume = 0

    def turn_on(self):
        # Włączamy telewizor.
        self.is_on = True

    def turn_off(self):
        # Wyłączamy telewizor.
        self.is_on = False

    def set_channel(self, new_channel_no):
        # Ustawiamy numer kanału.
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        # Zapisujemy nazwy dostępnych stacji.
        self.channels = channels_list

    def show_channels(self):
        # Wyświetlamy stacje wraz z numerami kanałów.
        print("Channel list:")
        for number, channel in enumerate(self.channels, start=1):
            print(number, channel)

    def volume_up(self):
        # Zwiększamy głośność tylko wtedy, gdy nie osiągnęła jeszcze maksimum.
        if self.volume < 10:
            self.volume = self.volume + 1

    def volume_down(self):
        # Zmniejszamy głośność tylko wtedy, gdy jest większa od zera.
        if self.volume > 0:
            self.volume = self.volume - 1

    def show_status(self):
        # Wyłączony telewizor nie pokazuje kanału ani poziomu głośności.
        if not self.is_on:
            print("TV is off")
        # Dla poprawnego numeru kanału pokazujemy jego nazwę.
        elif self.channel_no >= 1 and self.channel_no <= len(self.channels):
            print("TV is on, channel", self.channel_no, self.channels[self.channel_no - 1], "volume", self.volume)
        # Jeśli brak nazwy na liście, nadal pokazujemy numer i głośność.
        else:
            print("TV is on, channel", self.channel_no, "volume", self.volume)
