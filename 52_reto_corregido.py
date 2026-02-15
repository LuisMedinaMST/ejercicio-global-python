class BankAccount:
    def __init__(self, holder: str, balance: float):
        self.holder = holder
        self._balance = balance        # Protected attribute
        self.__transactions = []      # Private attribute

    # 1. Protected method to update the balance
    def _update_balance(self, amount):
        self._balance += amount
        print(f"New balance: {self._balance}")

    # 2. Private method to record the transaction
    def __log_transaction(self, amount):
        self.__transactions.append(amount)
        print(f"Transaction history updated.")

    # The public interface the user actually interacts with
    def deposit(self, amount):
        if amount > 0:
            print(f"Depositing ${amount}...")
            self._update_balance(amount)      # Calling protected
            self.__log_transaction(amount)     # Calling private
        else:
            print("Invalid deposit amount.")

    def display_history(self):
        # Since __transactions is private, we provide this 
        # public method to let users view it safely.
        print(f"History for {self.holder}: {self.__transactions}")

# Usage
account = BankAccount("Luis", 50000)
account.deposit(20000)
account.display_history()