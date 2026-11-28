from thermometer import Thermometer


def main():
    # Tworzymy termometr, włączamy go i wykonujemy pomiar
    thermometer = Thermometer()
    thermometer.turn_on()
    thermometer.measure_temperature()
    thermometer.show_temperature()

    # Wyłączamy termometr po wykonaniu pomiaru
    thermometer.turn_off()


if __name__ == "__main__":
    main()