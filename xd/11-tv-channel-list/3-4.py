# Importujemy klasę TV, która przechowuje również listę kanałów.
from tv import TV

# Tworzymy telewizor i pokazujemy pustą listę przed jej uzupełnieniem.
tv = TV()
tv.show_status()
tv.turn_on()
tv.show_channels()

# Ustawiamy listę dostępnych stacji i wyświetlamy ją ponownie.
tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])
tv.show_channels()
tv.show_status()

# Na końcu sprawdzamy status po wyłączeniu telewizora.
tv.turn_off()
tv.show_status()
