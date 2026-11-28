# Klasa opisująca konto bankowe
class BankAccount:
    # Konstruktor zapisuje numer konta i ustawia początkowe saldo na zero
    def __init__(self, account_number):
        self.account_number = account_number
        self.balance = 0

    # Wpłaca dodatnią kwotę na konto
    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
        else:
            print("Amount must be greater than zero")

    # Wypłaca kwotę, jeśli na koncie jest wystarczająca ilość pieniędzy
    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero")
        elif amount > self.balance:
            print("Insufficient funds on the account")
        else:
            self.balance = self.balance - amount

    # Wyświetla numer konta i saldo w wymaganym formacie
    def show_balance(self):
        formatted_balance = f"{self.balance:.2f}".replace(".", ",")
        print("Bank Account No:", self.account_number)
        print("Balance: PLN", formatted_balance)