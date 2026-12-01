
import sqlite3
import hashlib
import secrets
from datetime import datetime

DB_NAME = "truthshield_users.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()

    return salt, hashed


def verify_password(password, salt, stored_hash):
    _, hashed = hash_password(password, salt)
    return secrets.compare_digest(hashed, stored_hash)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS login_activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            login_time TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def register_user(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Username and password are required."

    salt, password_hash = hash_password(password)

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (username, salt, password_hash, role, created_at)
            VALUES (?, ?, ?, 'user', ?)
        """, (
            username,
            salt,
            password_hash,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "Username already exists."

    finally:
        conn.close()


def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT salt, password_hash, role
        FROM users
        WHERE username = ?
    """, (username.strip(),))

    result = cursor.fetchone()
    conn.close()

    if result and verify_password(password, result[0], result[1]):
        log_activity(username, "SUCCESS")
        return True, result[2]

    log_activity(username, "FAILED")
    return False, None


def log_activity(username, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO login_activity (username, login_time, status)
        VALUES (?, ?, ?)
    """, (
        username,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        status
    ))

    conn.commit()
    conn.close()
