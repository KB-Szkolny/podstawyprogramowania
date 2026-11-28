# Importujemy klasę z osobnego modułu, aby użyć jej w tym przykładzie.
from tv import TV

# Tworzymy telewizor i sprawdzamy jego stan przed oraz po włączeniu.
tv = TV()
tv.show_status()
tv.turn_on()
tv.show_status()

# Wyłączamy telewizor i ponownie wyświetlamy jego stan.
tv.turn_off()
tv.show_status()
