# Zadanie 1.5: srednia predkosc pojazdu - funkcja zwykla.

def avg_speed(distance, hours, minutes):
    # Minuty zamieniamy na czesc godziny.
    total_hours = hours + minutes / 60
    # Dzielimy droge przez calkowity czas podrozy.
    return distance / total_hours


# Pobieramy dane z klawiatury.
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

# Obliczamy predkosc i zaokraglamy ja do jednego miejsca po przecinku.
result = avg_speed(distance, hours, minutes)
print(f"Average speed: {result:.1f} km/h")
