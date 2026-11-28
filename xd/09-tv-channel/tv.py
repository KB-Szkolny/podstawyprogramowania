class TV:
    def __init__(self):
        # Telewizor jest wyłączony, a początkowym kanałem jest kanał 1.
        self.is_on = False
        self.channel_no = 1

    def turn_on(self):
        # Włączamy telewizor bez zmieniania wybranego kanału.
        self.is_on = True

    def turn_off(self):
        # Wyłączamy telewizor; numer kanału pozostaje zapamiętany.
        self.is_on = False

    def show_status(self):
        # Numer kanału pokazujemy tylko wtedy, gdy telewizor jest włączony.
        if self.is_on:
            print("TV is on, channel", self.channel_no)
        else:
            print("TV is off")
