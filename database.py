import sqlite3

# ------------------------------
# Create Tables (Run Automatically)
# ------------------------------
def init_db():
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    # Users table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    # Transactions table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        type TEXT,
        amount REAL,
        category TEXT,
        date TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()


# ------------------------------
# Add Transaction
# ------------------------------
def add_transaction(user_id, t_type, amount, category, date):
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO transactions (user_id, type, amount, category, date)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, t_type, amount, category, date))
    conn.commit()
    conn.close()


# ------------------------------
# View Transactions
# ------------------------------
def view_transactions(user_id):
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT id, type, amount, category, date 
        FROM transactions 
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))
    transactions = cur.fetchall()
    conn.close()
    return transactions


# Initialize database on import
init_db()
