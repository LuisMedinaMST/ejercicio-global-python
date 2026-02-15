class BankAccount:
    def __init__(self, holder: str, balance: float):
        self.holder = holder
        self.balance = balance
        self.transactions = []

    def deposit(self, deposit_amount):
        if deposit_amount > 0.00:
            self.balance += deposit_amount
            print(f"A new deposit has been made in the amount of {deposit_amount}")
            print(f"New balance: {self.balance}")
            self.transactions.append(deposit_amount)
            print(f"Transactions under this account: {self.transactions}")

account1 = BankAccount("Luis", 50000)
account1.deposit(20000)

                 
            







