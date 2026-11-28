# Importujemy klasę rachunku bankowego z modułu pomocniczego.
from bank_account import BankAccount

# Tworzymy konto, ustawiamy jego numer i sprawdzamy początkowe saldo.
account = BankAccount()
account.account_number = "12 3456 5555 9090 1111 0000 7722"
account.display()

# Wpłacamy pieniądze, a następnie próbujemy wykonać dwie wypłaty.
account.deposit(25.30)
account.display()
account.withdraw(31.70)
account.display()
account.withdraw(14)

# Ostatni wydruk pokazuje saldo po wykonanych operacjach.
account.display()
