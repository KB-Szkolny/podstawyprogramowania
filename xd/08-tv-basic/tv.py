class TV:
    def __init__(self):
        # Nowy telewizor rozpoczyna pracę jako wyłączony.
        self.is_on = False

    def turn_on(self):
        # Zmieniamy stan telewizora na włączony.
        self.is_on = True

    def turn_off(self):
        # Zmieniamy stan telewizora na wyłączony.
        self.is_on = False

    def show_status(self):
        # Wybieramy komunikat na podstawie aktualnego stanu telewizora.
        if self.is_on:
            print("TV is on")
        else:
            print("TV is off")
