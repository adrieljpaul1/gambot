import sqlite3

conn = sqlite3.connect("economy.db")

def setup():
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            balance INTEGER DEFAULT 1000
        )
    """)
    conn.commit()

def get_balance(user_id):
    row = conn.execute("SELECT balance FROM users WHERE id=?", (str(user_id),)).fetchone()
    if not row:
        conn.execute("INSERT INTO users (id, balance) VALUES (?, 1000)", (str(user_id),))
        conn.commit()
        return 1000
    return row[0]

def update_balance(user_id, amount):
    get_balance(user_id)  # ensure user exists
    conn.execute("UPDATE users SET balance = balance + ? WHERE id=?", (amount, str(user_id)))
    conn.commit()

def set_balance(user_id, amount):
    get_balance(user_id)
    conn.execute("UPDATE users SET balance = ? WHERE id=?", (amount, str(user_id)))
    conn.commit()

def get_leaderboard():
    return conn.execute("SELECT id, balance FROM users ORDER BY balance DESC LIMIT 10").fetchall()
