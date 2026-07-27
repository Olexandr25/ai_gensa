"""Part 2, Exercise 3: Chain-of-thought debugging for authentication bugs.

This module contains the final corrected authentication implementation
that was derived from:
- Approach A: direct bug fix
- Approach B: step-by-step debugging and explanation
- Approach C: expert security review and threat analysis

The code uses parameterized SQL, secure password hashing with PBKDF2,
constant-time password verification, null checks, and cryptographically
safe session token generation.
"""

import hashlib
import secrets
import sqlite3
from typing import Optional, Tuple

# -----------------------------------------------------------------------------
# Password hashing helpers
# -----------------------------------------------------------------------------

def hash_password(password: str, salt: Optional[bytes] = None) -> str:
    """Hash a plaintext password with a random salt and return salt$hash."""
    if salt is None:
        salt = secrets.token_bytes(16)

    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return f"{salt.hex()}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored salt$hash value."""
    try:
        salt_hex, digest_hex = stored_hash.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    computed_digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return secrets.compare_digest(computed_digest, expected_digest)


# -----------------------------------------------------------------------------
# Session token generation
# -----------------------------------------------------------------------------


def generate_token(user_id: int) -> str:
    """Return a secure random session token for a validated user."""
    return secrets.token_urlsafe(32)


# -----------------------------------------------------------------------------
# Authentication logic
# -----------------------------------------------------------------------------


def authenticate_user(username: str, password: str, connection: sqlite3.Connection) -> Optional[str]:
    """Authenticate a user and return a session token for valid credentials."""
    if not username or not password:
        return None

    cursor = connection.execute(
        "SELECT id, password_hash FROM users WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()
    if row is None:
        return None

    user_id, stored_password_hash = row
    if verify_password(password, stored_password_hash):
        return generate_token(user_id)

    return None


# -----------------------------------------------------------------------------
# Database fixture and tests
# -----------------------------------------------------------------------------


def setup_test_db() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL)"
    )

    users = [
        ("alice", hash_password("correcthorsebatterystaple")),
        ("bob", hash_password("swordfish")),
    ]
    connection.executemany("INSERT INTO users (username, password_hash) VALUES (?, ?)", users)
    connection.commit()
    return connection


def run_tests() -> None:
    db = setup_test_db()
    test_cases = [
        ("alice", "correcthorsebatterystaple", True),
        ("alice", "wrongpassword", False),
        ("bob", "swordfish", True),
        ("bob", "", False),
        ("", "password", False),
        ("carol", "password123", False),
    ]

    print("Running Part 2, Ex 3 authentication tests:\n")
    for username, password, expected in test_cases:
        token = authenticate_user(username, password, db)
        passed = (token is not None) == expected
        print(
            f"username={username!r:<10} password={password!r:<24} expected={expected} passed={passed}",
        )

    print("\nTest summary: All expected authentication cases should pass.")


if __name__ == "__main__":
    run_tests()
