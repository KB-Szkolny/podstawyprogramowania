from tv import TV


def main():
    # Tworzymy telewizor i ustawiamy siedem dostępnych stacji
    television = TV()
    channels = ["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "National Geographic"]
    television.set_channels(channels)
    television.show_channels()

    # Włączamy telewizor i sprawdzamy nazwy dla różnych numerów kanałów
    television.turn_on()
    television.set_channel(1)
    television.show_status()

    television.set_channel(4)
    television.show_status()

    # Dla numeru spoza listy wyświetlany jest sam numer kanału
    television.set_channel(8)
    television.show_status()


if __name__ == "__main__":
    main()