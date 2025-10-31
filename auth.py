import sqlite3
import hashlib
import os
from datetime import datetime

# ✅ Database connection
def get_db_connection():
    conn = sqlite3.connect("finance.db")
    conn.row_factory = sqlite3.Row
    return conn


# ✅ Password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ✅ Register a new user
def register_user(username, password):
    conn = get_db_connection()
    cur = conn.cursor()
    hashed_pw = hash_password(password)

    try:
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_pw))
        conn.commit()
        print(f"✅ User '{username}' registered successfully!")
        return True
    except sqlite3.IntegrityError:
        print(f"⚠️ Username '{username}' already exists!")
        return False
    finally:
        conn.close()


# ✅ Authenticate (Login) user
def authenticate_user(username, password):
    conn = get_db_connection()
    cur = conn.cursor()

    hashed_pw = hash_password(password)
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hashed_pw))
    user = cur.fetchone()

    conn.close()
    return user  # Returns user row if found, else None
