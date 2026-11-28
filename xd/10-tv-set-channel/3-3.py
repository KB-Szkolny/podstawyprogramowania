# Importujemy klasę TV z modułu tego ćwiczenia.
from tv import TV

# Tworzymy telewizor i najpierw sprawdzamy jego stan początkowy.
tv = TV()
tv.show_status()
tv.turn_on()

# Po włączeniu wybieramy kanał numer 5 i wyświetlamy nowy stan.
tv.set_channel(5)
tv.show_status()

# Wyłączenie ukrywa informację o kanale w komunikacie statusu.
tv.turn_off()
tv.show_status()
