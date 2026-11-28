class TV:
    def __init__(self):
        # Telewizor pamięta zasilanie, numer kanału i listę dostępnych stacji.
        self.is_on = False
        self.channel_no = 1
        self.channels = []

    def turn_on(self):
        # Włączamy telewizor.
        self.is_on = True

    def turn_off(self):
        # Wyłączamy telewizor.
        self.is_on = False

    def set_channel(self, new_channel_no):
        # Zapisujemy numer aktualnie wybranego kanału.
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        # Zastępujemy listę stacji listą przekazaną do metody.
        self.channels = channels_list

    def show_channels(self):
        # Numerujemy kanały od 1, aby ułatwić ich późniejszy wybór.
        print("Channel list:")
        for number, channel in enumerate(self.channels, start=1):
            print(number, channel)

    def show_status(self):
        # Informację o kanale wyświetlamy tylko dla włączonego telewizora.
        if self.is_on:
            print("TV is on, channel", self.channel_no)
        else:
            print("TV is off")
