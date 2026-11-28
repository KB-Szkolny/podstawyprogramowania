class BankAccount:
    def __init__(self):
        # Każde konto ma numer oraz saldo, które początkowo wynosi zero.
        self.account_number = ""
        self.balance = 0

    def deposit(self, amount):
        # Wpłata zwiększa saldo o podaną kwotę.
        self.balance = self.balance + amount

    def withdraw(self, amount):
        # Wypłata jest możliwa tylko wtedy, gdy na koncie wystarcza pieniędzy.
        if amount > self.balance:
            print("Insufficient funds on the account")
        else:
            self.balance = self.balance - amount

    def display(self):
        # Pokazujemy numer konta i aktualne saldo.
        print("Bank Account No:", self.account_number)
        print("Balance: PLN", self.balance)
