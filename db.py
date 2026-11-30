"""Database helper: works with MySQL (default) or SQLite."""
import sqlite3
import config

USE_MYSQL = config.DB_TYPE.lower() == "mysql"
if USE_MYSQL:
    import mysql.connector


def _connect(with_db=True):
    if USE_MYSQL:
        kw = dict(host=config.MYSQL_HOST, user=config.MYSQL_USER,
                  password=config.MYSQL_PASSWORD)
        if with_db:
            kw["database"] = config.MYSQL_DB
        return mysql.connector.connect(**kw)
    conn = sqlite3.connect(config.SQLITE_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def _run(sql, params=(), fetch=None, commit=False):
    if not USE_MYSQL:
        sql = sql.replace("%s", "?")
    conn = _connect()
    try:
        cur = conn.cursor(dictionary=True) if USE_MYSQL else conn.cursor()
        cur.execute(sql, params)
        result = None
        if fetch == "one":
            row = cur.fetchone()
            result = dict(row) if row else None
        elif fetch == "all":
            result = [dict(r) for r in cur.fetchall()]
        if commit:
            conn.commit()
        return result
    finally:
        conn.close()


def init_db():
    if USE_MYSQL:
        c = _connect(with_db=False)
        cur = c.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{config.MYSQL_DB}`")
        c.commit()
        c.close()
        ddl = """CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            role VARCHAR(10) NOT NULL DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"""
    else:
        ddl = """CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)"""
    _run(ddl, commit=True)


def create_user(name, email, password_hash, role="user"):
    _run("INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)",
         (name, email, password_hash, role), commit=True)


def get_user_by_email(email):
    return _run("SELECT * FROM users WHERE email = %s", (email,), fetch="one")


def get_user(user_id):
    return _run("SELECT * FROM users WHERE id = %s", (user_id,), fetch="one")


def list_users():
    return _run("SELECT id, name, email, role, created_at FROM users ORDER BY id", fetch="all")


def delete_user(user_id):
    _run("DELETE FROM users WHERE id = %s", (user_id,), commit=True)


def set_role(user_id, role):
    _run("UPDATE users SET role = %s WHERE id = %s", (role, user_id), commit=True)


def has_admin():
    row = _run("SELECT COUNT(*) AS n FROM users WHERE role = 'admin'", fetch="one")
    return row["n"] > 0
