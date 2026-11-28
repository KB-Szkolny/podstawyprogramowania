# Importujemy klasę termometru z modułu pomocniczego.
from thermometer import Thermometer

# Włączamy urządzenie, wykonujemy pomiar i pokazujemy wynik.
thermometer = Thermometer()
thermometer.turn_on()
thermometer.measure()
thermometer.display_temperature()

# Wyłączamy termometr po zakończeniu pomiaru.
thermometer.turn_off()
