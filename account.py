import hashlib


class Account:
    def __init__(self, acc_no: str, username: str, balance: float, pin: str, hashed: bool = False):
        self.acc_no   = acc_no
        self.username = username
        self.balance  = balance
        self.pin      = pin if hashed else self._hash(pin)

    @staticmethod
    def _hash(value: str) -> str:
        return hashlib.sha256(value.encode()).hexdigest()

    def verify_pin(self, raw_pin: str) -> bool:
        return self.pin == self._hash(raw_pin)

    def credit(self, amount: float):
        if amount <= 0:
            raise ValueError("Credit amount must be positive.")
        self.balance += amount

    def debit(self, amount: float):
        if amount <= 0:
            raise ValueError("Debit amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

    def check_balance(self) -> float:
        return self.balance

    def __repr__(self):
        return f"Account(acc_no={self.acc_no}, balance={self.balance:.2f})"
