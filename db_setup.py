import sqlite3

DB = "banking.db"

def init_db():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS accounts (
                acc_no   TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                balance  REAL NOT NULL DEFAULT 0.0,
                pin      TEXT NOT NULL,
                FOREIGN KEY (username) REFERENCES users(username)
            )
        """)
    print("[✔] Database initialised successfully.")

if __name__ == "__main__":
    init_db()
