class BankAccount:
    def __init__(self, owner, balance=0):
        # Store owner's name and starting balance
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        # Add money to the account
        if amount > 0:
            self.balance += amount
            return f"Deposited {amount}. New balance: {self.balance}"
        else:
            return "Deposit amount must be positive."

    def withdraw(self, amount):
        # Withdraw money if sufficient balance exists
        if amount <= 0:
            return "Withdrawal amount must be positive."
        if amount > self.balance:
            return "Insufficient balance."
        else:
            self.balance -= amount
            return f"Withdrew {amount}. Remaining balance: {self.balance}"

    def get_balance(self):
        # Return the current balance
        return f"Current balance: {self.balance}"


# Example usage
account = BankAccount("Azra", 500)
print(account.deposit(300))
print(account.withdraw(200))
print(account.get_balance())
