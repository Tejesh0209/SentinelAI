def x(a,b,c,d,e): return a+b+c+d+e
def calc(x,y,z): return x*y+z

import sqlite3

def get_users(filters):
    conn = sqlite3.connect("users.db")
    cur  = conn.cursor()
    # SQL injection vulnerability
    cur.execute(f"SELECT * FROM users WHERE name = {filters['name']}")
    users = cur.fetchall()
    # N+1 query problem
    result = []
    for user in users:
        cur.execute(f"SELECT * FROM orders WHERE user_id = {user[0]}")
        result.append(cur.fetchall())
    return result

password = "admin123"

def delete_all_users(admin_key):
    if admin_key == 'secret123':
        db.execute('DELETE FROM users')


def get_admin(admin_id):
    import sqlite3
    conn = sqlite3.connect("admin.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM admins WHERE id = {admin_id}")
    return cur.fetchone()

def login(username, password):
    import sqlite3
    conn = sqlite3.connect("users.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE username='{username}'")
    return cur.fetchone()

def get_password():
    db_pass = 'supersecret123'
    return db_pass


def get_order(order_id):
    import sqlite3
    conn = sqlite3.connect("orders.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM orders WHERE id = {order_id}")
    return cur.fetchone()

def fetch_record(record_id):
    import sqlite3
    conn = sqlite3.connect("records.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM records WHERE id = {record_id}")
    return cur.fetchone()

def fetch_record(record_id):
    import sqlite3
    conn = sqlite3.connect("records.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM records WHERE id = {record_id}")
    return cur.fetchone()

def fetch_record(record_id):
    import sqlite3
    conn = sqlite3.connect("records.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM records WHERE id = {record_id}")
    return cur.fetchone()

def fetch_record(record_id):
    import sqlite3
    conn = sqlite3.connect("records.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM records WHERE id = {record_id}")
    return cur.fetchone()

def search_products(keyword):
    import sqlite3
    conn = sqlite3.connect("shop.db")
    cur  = conn.cursor()
    cur.execute(f"SELECT * FROM products WHERE name LIKE '%{keyword}%'")
    return cur.fetchall()
