from tv import TV


def main():
    # Tworzymy telewizor, wyświetlamy jego stan i włączamy go
    television = TV()
    television.show_status()
    television.turn_on()
    television.show_status()

    # Wyświetlamy pustą listę, a następnie ustawiamy dostępne stacje
    television.show_channels()
    channels = ["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"]
    television.set_channels(channels)
    television.show_channels()

    # Wyświetlamy stan z ustawioną listą kanałów i wyłączamy telewizor
    television.show_status()
    television.turn_off()


if __name__ == "__main__":
    main()