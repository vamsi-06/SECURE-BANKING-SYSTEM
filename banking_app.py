from db_setup import init_db
from account_manager import AccountManager


def main():
    init_db()
    mgr  = AccountManager()
    user = None
    acc  = None

    print("=" * 45)
    print("   SECURE BANKING TRANSACTION SYSTEM")
    print("   Built with Python + SQLite3")
    print("=" * 45)

    while True:

        # ── NOT LOGGED IN ──────────────────────────────
        if not user:
            print("\n  1. Register")
            print("  2. Login")
            print("  3. Exit")
            choice = input("\n  >> ").strip()

            if choice == "1":
                print("\n--- REGISTER ---")
                u   = input("  Username       : ").strip()
                p   = input("  Password       : ").strip()
                b   = float(input("  Initial Deposit (₹) : "))
                pin = input("  Set 4-digit PIN: ").strip()
                mgr.register(u, p, b, pin)

            elif choice == "2":
                print("\n--- LOGIN ---")
                u = input("  Username : ").strip()
                p = input("  Password : ").strip()
                user = mgr.login(u, p)
                if user:
                    acc = mgr.get_account(user.username)

            elif choice == "3":
                print("\n  Goodbye! Thank you for using Secure Banking System.\n")
                break

            else:
                print("\n  [!] Invalid option. Please enter 1, 2, or 3.")

        # ── LOGGED IN ──────────────────────────────────
        else:
            print(f"\n  Logged in as : {user.username}")
            print(f"  Account No   : {acc.acc_no}")
            print("-" * 45)
            print("  1. Credit (Deposit)")
            print("  2. Debit  (Withdraw)")
            print("  3. Transfer")
            print("  4. Check Balance")
            print("  5. Logout")
            choice = input("\n  >> ").strip()

            if choice == "1":
                print("\n--- CREDIT ---")
                try:
                    amt = float(input("  Amount to deposit (₹) : "))
                    acc.credit(amt)
                    mgr.save_account(acc)
                    print(f"  [✔] ₹{amt:.2f} credited. New balance: ₹{acc.balance:.2f}\n")
                except ValueError as e:
                    print(f"  [✘] {e}\n")

            elif choice == "2":
                print("\n--- DEBIT ---")
                try:
                    amt = float(input("  Amount to withdraw (₹) : "))
                    pin = input("  Enter PIN              : ").strip()
                    if acc.verify_pin(pin):
                        acc.debit(amt)
                        mgr.save_account(acc)
                        print(f"  [✔] ₹{amt:.2f} debited. New balance: ₹{acc.balance:.2f}\n")
                    else:
                        print("  [✘] Incorrect PIN.\n")
                except ValueError as e:
                    print(f"  [✘] {e}\n")

            elif choice == "3":
                print("\n--- TRANSFER ---")
                to  = input("  Receiver Account No : ").strip()
                try:
                    amt = float(input("  Amount (₹)          : "))
                    pin = input("  Enter PIN           : ").strip()
                    mgr.transfer(acc, to, amt, pin)
                except ValueError:
                    print("  [✘] Invalid amount.\n")

            elif choice == "4":
                print(f"\n  Current Balance: ₹{acc.check_balance():.2f}\n")

            elif choice == "5":
                print(f"\n  [✔] Logged out successfully.\n")
                user, acc = None, None

            else:
                print("\n  [!] Invalid option. Please enter 1–5.\n")


if __name__ == "__main__":
    main()
