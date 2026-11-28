class C:
    def __init__(self):
        # Słownik łączy oznaczenie sektora z liczbą znajdujących się w nim kibiców.
        self.sectors = {}

    def m1(self, sector, fans):
        # Ustawiamy lub aktualizujemy liczbę kibiców w wybranym sektorze.
        self.sectors[sector] = fans

    def m2(self, sector_names):
        # Sumujemy kibiców tylko w sektorach istniejących w słowniku.
        total = 0
        for sector in sector_names:
            if sector in self.sectors:
                total = total + self.sectors[sector]
        # Zwracamy łączną liczbę kibiców w odnalezionych sektorach.
        return total
