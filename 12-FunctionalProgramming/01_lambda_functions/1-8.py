# Zadanie 1.8: inicjaly imienia i nazwiska.

# Indeks 0 pobiera pierwsza litere, upper() zamienia ja na wielka litere.
initials = lambda name, surname: name[0].upper() + surname[0].upper()

# Testujemy funkcje dla przykladowych danych.
print(initials("Lucy", "Smith"))
