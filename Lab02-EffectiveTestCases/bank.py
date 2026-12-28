class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        if not owner or not owner.strip():
            raise ValueError("Owner name cannot be empty")
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner.strip()
        self.balance = float(balance)

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def transfer(self, target: "BankAccount", amount: float) -> None:
        if not isinstance(target, BankAccount):
            raise TypeError("Target must be a BankAccount")
        if target is self:
            raise ValueError("Cannot transfer to the same account")
        self.withdraw(amount)
        target.deposit(amount)