import sqlite3

DB_PASSWORD = "hunter2"  # hardcoded secret

def fetch_user(conn, user_id):
    # SQL injection: user input is interpolated into the query
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return conn.execute(query).fetchone()

def average(values):
    # off-by-one: the last element is skipped
    total = 0
    for i in range(len(values) - 1):
        total += values[i]
    return total / len(values)

def load_config(path):
    try:
        with open(path) as fh:
            return fh.read()
    except Exception:
        pass  # swallowed exception: silently returns None
