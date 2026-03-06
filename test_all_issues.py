import os
import sqlite3
import pickle
import subprocess
import hashlib

# ── SQL Injection (Security Agent) ───────────────────────────────
def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cur.fetchone()

# ── Hardcoded Secrets (Security Agent) ───────────────────────────
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD    = "supersecret123"
API_TOKEN      = "sk-prod-abc123xyz"

# ── Command Injection (Security Agent) ───────────────────────────
def run_report(filename):
    os.system(f"python reports/{filename}")

# ── Insecure Deserialization (Security Agent) ─────────────────────
def load_session(data):
    return pickle.loads(data)

# ── N+1 Query (Performance Agent) ────────────────────────────────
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

# ── No Caching (Performance Agent) ───────────────────────────────
def get_config():
    with open("config.json") as f:
        import json
        return json.load(f)   # reads file on every call, no cache

# ── God Function (Architecture Agent) ────────────────────────────
def process_everything(user_id, order_id, product_id, 
                        discount, coupon, address, 
                        payment, notify, log):
    # does auth, DB queries, email, logging all in one function
    conn = sqlite3.connect("app.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id={user_id}")
    user = cur.fetchone()
    cur.execute(f"SELECT * FROM orders WHERE id={order_id}")
    order = cur.fetchone()
    cur.execute(f"UPDATE orders SET discount={discount} WHERE id={order_id}")
    conn.commit()
    if notify:
        os.system(f"echo 'Order {order_id} processed' | mail {user[2]}")
    if log:
        open("app.log", "a").write(f"{user_id},{order_id}\n")
    return {"user": user, "order": order}

# ── Style Issues ──────────────────────────────────────────────────
def x(a,b,c,d,e):   # bad name, too many params
    return a+b+c+d+e

def calc(l):         # single letter param, no type hints
    s=0
    for i in l:
        s=s+i
    return s

# ── Weak Hashing (Security Agent) ────────────────────────────────
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()  # MD5 is broken

# ── Missing Error Handling (Style Agent) ─────────────────────────
def read_file(path):
    return open(path).read()   # no try/except, no close()
