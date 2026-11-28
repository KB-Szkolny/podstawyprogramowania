# Importujemy klasę opisującą sektory stadionu i liczbę kibiców.
from c import C

# Zapisujemy przykładową liczbę kibiców w każdym sektorze.
stadium = C()
stadium.sectors = {"A": 120, "D": 150, "G": 90, "K": 110}

# Aktualizujemy liczbę kibiców w sektorze G za pomocą metody klasy.
stadium.m1("G", 130)

# Sumujemy frekwencję sektorów wymienionych w przekazanym napisie.
print(stadium.m2("GD"))
print(stadium.m2("KEJ"))
