# Importujemy klasę z modułu zawierającego obsługę telewizora i kanału.
from tv import TV

# Domyślnie telewizor ma ustawiony kanał numer 1.
tv = TV()
tv.show_status()
tv.turn_on()
tv.show_status()

# Sprawdzamy, jak zmienia się komunikat po wyłączeniu telewizora.
tv.turn_off()
tv.show_status()
