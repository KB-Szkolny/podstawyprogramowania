class TV:
    def __init__(self):
        # Numer kanału jest liczony od 1, a lista stacji początkowo jest pusta.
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
        # Zapamiętujemy numer wybranego kanału.
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        # Przechowujemy nazwy stacji w kolejności odpowiadającej numerom kanałów.
        self.channels = channels_list

    def show_channels(self):
        # Numer listy zaczyna się od 1, tak jak numeracja kanałów w telewizorze.
        print("Channel list:")
        for number, channel in enumerate(self.channels, start=1):
            print(number, channel)

    def show_status(self):
        # Gdy telewizor jest wyłączony, nie pokazujemy aktualnego kanału.
        if not self.is_on:
            print("TV is off")
        # Lista Pythona zaczyna się od indeksu 0, więc odejmujemy 1 od numeru kanału.
        elif self.channel_no >= 1 and self.channel_no <= len(self.channels):
            print("TV is on, channel " + str(self.channel_no) + " (" + self.channels[self.channel_no - 1] + ")")
        # Przy numerze spoza listy pokazujemy sam numer, bez nazwy stacji.
        else:
            print("TV is on, channel", self.channel_no)
