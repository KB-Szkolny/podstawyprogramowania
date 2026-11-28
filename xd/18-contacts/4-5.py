# Importujemy klasy Contact i ContactList.
from contact import Contact
from contact_list import ContactList

# Lista będzie przechowywać kolejne utworzone obiekty kontaktów.
contacts = ContactList()

# Tworzymy kontakt, uzupełniamy jego dane i dodajemy go do listy.
contact1 = Contact()
contact1.name = "John Brown"
contact1.email = "brown@onet.pl"
contact1.telephone = "555234000"
contacts.add(contact1)

# Każdy kontakt jest osobnym obiektem z własnymi danymi.
contact2 = Contact()
contact2.name = "Anna May"
contact2.email = "am@o2.pl"
contact2.telephone = "232000199"
contacts.add(contact2)

contact3 = Contact()
contact3.name = "George Small"
contact3.email = "smallg@google.pl"
contact3.telephone = "222999100"
contacts.add(contact3)

# Dodajemy czwarty kontakt w taki sam sposób.
contact4 = Contact()
contact4.name = "Paola Big"
contact4.email = "bigpaola@poczta.pl"
contact4.telephone = "100200300"
contacts.add(contact4)

# Wyświetlamy wszystkie osoby przechowywane na liście.
contacts.display()
