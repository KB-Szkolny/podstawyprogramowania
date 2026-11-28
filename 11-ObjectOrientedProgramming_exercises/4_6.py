from bank_account import BankAccount


def main():
    # Tworzymy konto bankowe i wyświetlamy początkowe saldo
    account = BankAccount("12 3456 5555 9090 1111 0000 7722")
    account.show_balance()

    # Wpłacamy pieniądze, a następnie próbujemy wypłacić za dużą kwotę
    account.deposit(25.30)
    account.show_balance()
    account.withdraw(31.70)
    account.show_balance()

    # Wypłacamy kwotę, która mieści się w dostępnym saldzie
    account.withdraw(14)
    account.show_balance()


if __name__ == "__main__":
    main()