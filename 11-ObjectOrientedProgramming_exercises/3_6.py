from tv import TV


def main():
    # Tworzymy telewizor, włączamy go i wyświetlamy początkową głośność
    television = TV()
    television.turn_on()
    television.show_status()

    # Zwiększamy głośność do maksymalnej wartości 10
    for _ in range(12):
        television.volume_up()
    television.show_status()

    # Zmniejszamy głośność do minimalnej wartości 0
    for _ in range(12):
        television.volume_down()
    television.show_status()


if __name__ == "__main__":
    main()