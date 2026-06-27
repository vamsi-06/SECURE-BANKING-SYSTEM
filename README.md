# Secure Banking Transaction System
**Python | SQLite3 | OOP | JDBC-style Transactions**

A full-stack terminal-based banking application built in Python, simulating core financial operations with security and atomicity at its core.

## Features
- Register a new user account with hashed password + PIN
- Login with credential validation
- Credit (deposit), Debit (withdraw), Transfer funds
- Check account balance
- Atomic fund transfers — commit/rollback guarantee
- SQL injection prevention via parameterised queries
- SHA-256 password and PIN hashing

## Project Structure
```
banking_system/
├── banking_app.py       # Entry point — main menu loop
├── account_manager.py   # DB operations: register, login, transfer
├── account.py           # Account class — credit, debit, verify PIN
├── user.py              # User class — password hashing & validation
├── db_setup.py          # SQLite3 DB initialisation
└── banking.db           # Auto-created on first run
```

## How to Run
```bash
# 1. Clone the repo
git clone https://github.com/vamsi-06/secure-banking-system
cd secure-banking-system

# 2. Run directly — no pip installs needed (uses built-in sqlite3)
python banking_app.py
```

## Java → Python Mapping
| Java / JDBC | Python Equivalent |
|---|---|
| `DriverManager.getConnection()` | `sqlite3.connect("banking.db")` |
| `PreparedStatement` | `cursor.execute("WHERE id=?", (val,))` |
| `commit()` / `rollback()` | `with sqlite3.connect() as conn:` |
| `ResultSet` | `cursor.fetchone()` / `fetchall()` |
| `MessageDigest` (SHA-256) | `hashlib.sha256()` |

## Tech Stack
- **Language:** Python 3.x
- **Database:** SQLite3 (built-in)
- **Security:** hashlib SHA-256, parameterised queries
- **Paradigm:** Object-Oriented Programming (4 core classes)
- **IDE:** PyCharm / VS Code
