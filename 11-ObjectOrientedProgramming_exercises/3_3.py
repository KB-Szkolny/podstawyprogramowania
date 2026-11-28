from tv import TV


def main():
    # Tworzymy telewizor i wyświetlamy jego początkowy stan
    television = TV()
    television.show_status()

    # Włączamy telewizor i sprawdzamy ustawiony kanał
    television.turn_on()
    television.show_status()

    # Zmieniamy kanał na numer 5 i ponownie wyświetlamy stan
    television.set_channel(5)
    television.show_status()

    television.turn_off()
    television.show_status()


if __name__ == "__main__":
    main()