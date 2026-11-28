from tv import TV


def main():
    # Tworzymy telewizor i sprawdzamy jego stan przed oraz po włączeniu
    television = TV()
    television.show_status()

    television.turn_on()
    television.show_status()

    television.turn_off()
    television.show_status()


if __name__ == "__main__":
    main()