import sqlite3
import uuid

from user import User
from account import Account

DB = "banking.db"


class AccountManager:

    # ── REGISTER ──────────────────────────────────────────────────────────
    def register(self, username: str, password: str, initial_balance: float, pin: str) -> bool:
        user   = User(username, password)
        acc_no = str(uuid.uuid4())[:8].upper()
        acc    = Account(acc_no, username, initial_balance, pin)

        try:
            with sqlite3.connect(DB) as conn:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO users VALUES (?, ?)",
                    (user.username, user.password)
                )
                cur.execute(
                    "INSERT INTO accounts VALUES (?, ?, ?, ?)",
                    (acc.acc_no, acc.username, acc.balance, acc.pin)
                )
            print(f"\n[✔] Registration successful!")
            print(f"    Your Account Number : {acc_no}")
            print(f"    Keep it safe — you'll need it for transfers.\n")
            return True

        except sqlite3.IntegrityError:
            print("\n[✘] Username already exists. Please choose a different username.\n")
            return False

    # ── LOGIN ─────────────────────────────────────────────────────────────
    def login(self, username: str, password: str):
        with sqlite3.connect(DB) as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT password FROM users WHERE username = ?",
                (username,)
            )
            row = cur.fetchone()

        if not row:
            print("\n[✘] Username not found.\n")
            return None

        user = User(username, row[0], hashed=True)
        if user.validate_password(password):
            print(f"\n[✔] Welcome back, {username}!\n")
            return user

        print("\n[✘] Incorrect password.\n")
        return None

    # ── GET ACCOUNT ───────────────────────────────────────────────────────
    def get_account(self, username: str):
        with sqlite3.connect(DB) as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT acc_no, username, balance, pin FROM accounts WHERE username = ?",
                (username,)
            )
            row = cur.fetchone()

        if row:
            return Account(*row, hashed=True)
        return None

    # ── SAVE ACCOUNT (update balance) ─────────────────────────────────────
    def save_account(self, acc: Account):
        with sqlite3.connect(DB) as conn:
            conn.execute(
                "UPDATE accounts SET balance = ? WHERE acc_no = ?",
                (acc.balance, acc.acc_no)
            )

    # ── TRANSFER (atomic — commit/rollback) ───────────────────────────────
    def transfer(self, sender: Account, receiver_acc_no: str, amount: float, pin: str) -> bool:
        if not sender.verify_pin(pin):
            print("\n[✘] Incorrect PIN. Transfer cancelled.\n")
            return False

        try:
            with sqlite3.connect(DB) as conn:
                cur = conn.cursor()

                # Check receiver exists
                cur.execute(
                    "SELECT balance FROM accounts WHERE acc_no = ?",
                    (receiver_acc_no,)
                )
                row = cur.fetchone()
                if not row:
                    print("\n[✘] Receiver account not found.\n")
                    return False

                if sender.balance < amount:
                    raise ValueError("Insufficient funds.")

                # Both updates in ONE transaction — atomic
                cur.execute(
                    "UPDATE accounts SET balance = balance - ? WHERE acc_no = ?",
                    (amount, sender.acc_no)
                )
                cur.execute(
                    "UPDATE accounts SET balance = balance + ? WHERE acc_no = ?",
                    (amount, receiver_acc_no)
                )
                sender.balance -= amount

            print(f"\n[✔] ₹{amount:.2f} transferred successfully to {receiver_acc_no}.\n")
            return True

        except ValueError as e:
            print(f"\n[✘] Transfer failed: {e}\n")
            return False
