# Zadanie 1.6: srednia predkosc pojazdu - lambda.

# Lambda najpierw zamienia minute na godziny, potem dzieli dystans przez czas.
avg_speed = lambda distance, hours, minutes: distance / (hours + minutes / 60)

# Pobieramy dane z klawiatury.
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

# Obliczamy i wyswietlamy srednia predkosc.
result = avg_speed(distance, hours, minutes)
print(f"Average speed: {result:.1f} km/h")
