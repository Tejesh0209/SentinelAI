import sqlite3
import os

def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cur.fetchone()

SECRET = "hardcoded_secret_123"
