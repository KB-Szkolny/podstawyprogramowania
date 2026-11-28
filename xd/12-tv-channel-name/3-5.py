# Importujemy klasę obsługującą nazwane kanały telewizyjne.
from tv import TV

# Ustawiamy nazwy stacji i włączamy telewizor.
tv = TV()
tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "Canal+"])
tv.turn_on()

# Numery kanałów 4, 7 i 2 wskazują odpowiednie elementy listy.
tv.set_channel(4)
tv.show_status()
tv.set_channel(7)
tv.show_status()
tv.set_channel(2)
tv.show_status()

# Kanał 9 nie ma nazwy na liście, więc status pokaże tylko jego numer.
tv.set_channel(9)
tv.show_status()

# Po wyłączeniu nie wyświetlamy już nazwy kanału.
tv.turn_off()
tv.show_status()
