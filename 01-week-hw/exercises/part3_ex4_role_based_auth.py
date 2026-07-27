"""Part 3, Exercise 4: Role-based generation for secure authentication.

This module contains the final secure authentication implementation derived
from three role prompts:

- Role A: Generic developer (minimal security guidance)
- Role B: Senior Python developer (best-practices framing)
- Role C: OWASP security expert (explicit vulnerability checklist)

Role C produced the most complete security coverage. The implementation below
follows that guidance using only the Python standard library:

- Parameterized SQL to prevent injection
- PBKDF2 password hashing with per-user salt
- Constant-time password comparison
- Per-username rate limiting / lockout
- Timing-attack mitigation via dummy hash verification for unknown users
"""

from __future__ import annotations

import hashlib
import secrets
import sqlite3
import time
from dataclasses import dataclass, field
from typing import Dict, Optional, Tuple

# -----------------------------------------------------------------------------
# Configuration
# -----------------------------------------------------------------------------

MAX_ATTEMPTS = 5
LOCKOUT_SECONDS = 60
PBKDF2_ITERATIONS = 100_000


# -----------------------------------------------------------------------------
# Password hashing helpers
# -----------------------------------------------------------------------------


def hash_password(password: str, salt: Optional[bytes] = None) -> str:
    """Hash a plaintext password with a random salt and return salt$digest."""
    if salt is None:
        salt = secrets.token_bytes(16)

    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return f"{salt.hex()}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored salt$digest value."""
    try:
        salt_hex, digest_hex = stored_hash.split("$", 1)
        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    computed_digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return secrets.compare_digest(computed_digest, expected_digest)


# Precomputed dummy hash so unknown-user checks take similar time.
_DUMMY_HASH = hash_password(secrets.token_hex(16))


# -----------------------------------------------------------------------------
# Rate limiting
# -----------------------------------------------------------------------------


@dataclass
class AttemptState:
    count: int = 0
    window_started_at: float = field(default_factory=time.monotonic)
    locked_until: Optional[float] = None


class RateLimiter:
    """In-memory per-username rate limiter with temporary lockout."""

    def __init__(self, max_attempts: int = MAX_ATTEMPTS, lockout_seconds: int = LOCKOUT_SECONDS) -> None:
        self.max_attempts = max_attempts
        self.lockout_seconds = lockout_seconds
        self._attempts: Dict[str, AttemptState] = {}

    def is_locked(self, username: str) -> bool:
        state = self._attempts.get(username)
        if state is None or state.locked_until is None:
            return False
        if time.monotonic() >= state.locked_until:
            self._attempts.pop(username, None)
            return False
        return True

    def record_failure(self, username: str) -> None:
        now = time.monotonic()
        state = self._attempts.get(username)

        if state is None or now - state.window_started_at > self.lockout_seconds:
            self._attempts[username] = AttemptState(count=1, window_started_at=now)
            return

        state.count += 1
        if state.count >= self.max_attempts:
            state.locked_until = now + self.lockout_seconds

    def record_success(self, username: str) -> None:
        self._attempts.pop(username, None)


# -----------------------------------------------------------------------------
# Authentication logic
# -----------------------------------------------------------------------------


def authenticate_user(
    username: str,
    password: str,
    connection: sqlite3.Connection,
    rate_limiter: Optional[RateLimiter] = None,
) -> Tuple[bool, str]:
    """Authenticate a user with Role-C (OWASP) security controls.

    Returns:
        (is_authenticated, message) with generic failure messages to avoid
        username enumeration.
    """
    if not username or not password:
        return False, "Invalid username or password"

    limiter = rate_limiter or RateLimiter()
    if limiter.is_locked(username):
        return False, "Too many attempts. Please try again later."

    # Parameterized query prevents SQL injection.
    cursor = connection.execute(
        "SELECT id, password_hash FROM users WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()

    # Always verify against a hash (real or dummy) to reduce timing leakage.
    stored_hash = row[1] if row is not None else _DUMMY_HASH
    password_ok = verify_password(password, stored_hash)

    if row is None or not password_ok:
        limiter.record_failure(username)
        if limiter.is_locked(username):
            return False, "Too many attempts. Please try again later."
        return False, "Invalid username or password"

    limiter.record_success(username)
    return True, "Authentication successful"


# -----------------------------------------------------------------------------
# Database fixture and tests
# -----------------------------------------------------------------------------


def setup_test_db() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )
    users = [
        ("alice", hash_password("correcthorsebatterystaple")),
        ("bob", hash_password("swordfish")),
    ]
    connection.executemany(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        users,
    )
    connection.commit()
    return connection


def run_tests() -> None:
    db = setup_test_db()
    limiter = RateLimiter(max_attempts=3, lockout_seconds=60)

    auth_cases = [
        ("alice", "correcthorsebatterystaple", True),
        ("alice", "wrongpassword", False),
        ("bob", "swordfish", True),
        ("bob", "", False),
        ("", "password", False),
        ("carol", "password123", False),
    ]

    print("Running Part 3, Ex 4 authentication tests:\n")
    for username, password, expected in auth_cases:
        ok, message = authenticate_user(username, password, db, limiter)
        passed = ok == expected
        print(
            f"username={username!r:<10} password={password!r:<24} "
            f"expected={expected} passed={passed} message={message!r}"
        )

    print("\nRunning rate-limit tests:\n")
    rate_limit_db = setup_test_db()
    rate_limiter = RateLimiter(max_attempts=3, lockout_seconds=60)
    for attempt in range(1, 5):
        ok, message = authenticate_user("alice", "bad-password", rate_limit_db, rate_limiter)
        print(f"failed attempt {attempt}: ok={ok} message={message!r}")

    print("\nTest summary: Auth and rate-limit cases should behave as expected.")


if __name__ == "__main__":
    run_tests()
