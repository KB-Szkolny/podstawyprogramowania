# Zadanie 1.3: przeliczanie m/s na km/h - funkcja zwykla.

# 1 m/s to 3.6 km/h, wiec mnozymy wartosc przez 3.6.
def ms_to_kmh(ms):
    return ms * 3.6


# Przeliczamy przykladowe predkosci z tresci zadania.
for speed in [10, 35]:
    kmh = ms_to_kmh(speed)
    print(f"{speed} m/s = {kmh:g} km/h")
