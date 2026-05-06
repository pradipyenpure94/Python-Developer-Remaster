"""Bank account operations"""

class BankAccount:
    """Bank account operations"""
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        """To deposit amount"""
        self.balance += amount

    def withdraw(self, amount):
        """To withdraw amount"""
        self.balance -= amount

    def show_balance(self):
        """Current Balance"""
        print(f"Current Balance: {self.balance}")

obj = BankAccount(1000)
obj.deposit(250)
obj.withdraw(50)
obj.show_balance()
