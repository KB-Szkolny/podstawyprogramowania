# Zadanie 1.4: przeliczanie m/s na km/h - lambda.

# Mnozenie przez 3.6 konwertuje metry na sekunde na kilometry na godzine.
ms_to_kmh = lambda ms: ms * 3.6

# Przeliczamy przykladowe wartosci.
for speed in [10, 35]:
    kmh = ms_to_kmh(speed)
    print(f"{speed} m/s = {kmh:g} km/h")
