import os
import sqlite3
import pickle
import hashlib

# SQL Injection
def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cur.fetchone()

# Hardcoded secrets
AWS_KEY     = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD = "supersecret123"

# Command injection
def run_report(filename):
    os.system(f"python reports/{filename}")

# Insecure deserialization
def load_session(data):
    return pickle.loads(data)

# N+1 query
def get_all_orders():
    conn  = sqlite3.connect("app.db")
    cur   = conn.cursor()
    cur.execute("SELECT id FROM users")
    users = cur.fetchall()
    result = []
    for user in users:
        cur.execute(f"SELECT * FROM orders WHERE user_id = {user[0]}")
        result.append(cur.fetchall())
    return result

# God function - SRP violation
def process_everything(user_id, order_id, product_id,
                        discount, coupon, address,
                        payment, notify, log):
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id={user_id}")
    user = cur.fetchone()
    cur.execute(f"UPDATE orders SET discount={discount} WHERE id={order_id}")
    conn.commit()
    if notify:
        os.system(f"echo 'Order processed' | mail {user[2]}")
    return user

# Weak hashing
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# Style issues
def x(a,b,c,d,e):
    return a+b+c+d+e

def calc(l):
    s=0
    for i in l:
        s=s+i
    return s
