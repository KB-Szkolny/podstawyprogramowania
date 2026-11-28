from tv import TV


def main():
    # Tworzymy telewizor i sprawdzamy jego stan przed włączeniem
    television = TV()
    television.show_status()

    # Po włączeniu wyświetlany jest także aktualny numer kanału
    television.turn_on()
    television.show_status()

    # Po wyłączeniu telewizora numer kanału nie jest wyświetlany
    television.turn_off()
    television.show_status()


if __name__ == "__main__":
    main()