# Importujemy klasę TV z obsługą listy kanałów i poziomu głośności.
from tv import TV

# Konfigurujemy telewizor, włączamy go i wyświetlamy początkową głośność.
tv = TV()
tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])
tv.turn_on()
tv.show_status()

# Podnosimy głośność wielokrotnie, aby sprawdzić jej maksymalny limit.
for _ in range(12):
    tv.volume_up()
tv.show_status()

# Obniżamy głośność wielokrotnie, aby sprawdzić, że nie spada poniżej zera.
for _ in range(12):
    tv.volume_down()
tv.show_status()
