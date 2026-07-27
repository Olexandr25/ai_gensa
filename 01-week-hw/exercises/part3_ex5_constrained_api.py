"""Part 3, Exercise 5: Constrained output format for a Flask users API.

This module contains the final POST /api/users implementation derived from
comparing constrained-prompt outputs across Nova Lite, Mistral 7B, Gemma 3 4B,
and GPT-OSS 20B.

GPT-OSS followed the structured prompt most closely. The code below keeps the
required stack and response shape:

- Flask-RESTful Resource class
- SQLAlchemy ORM (injection-safe persistence)
- bcrypt password hashing
- Input validation with descriptive 400 errors
- Documented request/response formats and example curl usage

Dependencies:
    pip install flask flask-restful flask-sqlalchemy bcrypt
"""

from __future__ import annotations

import re
from typing import Any, Dict, Optional, Tuple, Union

import bcrypt
from flask import Flask, request
from flask_restful import Api, Resource
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError

# -----------------------------------------------------------------------------
# 1. Imports / app setup
# -----------------------------------------------------------------------------

app = Flask(__name__)
app.config.update(
    SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
    SQLALCHEMY_TRACK_MODIFICATIONS=False,
)
db = SQLAlchemy(app)
api = Api(app)

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# -----------------------------------------------------------------------------
# 2. Resource class definition
# -----------------------------------------------------------------------------


class User(db.Model):
    """SQLAlchemy user model used by the create-user endpoint."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)

    def to_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "username": self.username, "email": self.email}


def validate_user_payload(data: Dict[str, Any]) -> Optional[str]:
    """Return an error message if payload is invalid, otherwise None."""
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not isinstance(username, str) or not isinstance(email, str) or not isinstance(password, str):
        return "username, email, and password are required as strings."

    if not USERNAME_RE.fullmatch(username):
        return "username must be 3-20 characters and contain only letters, digits, or underscores."

    if not EMAIL_RE.fullmatch(email):
        return "email must be a valid email address."

    if len(password) < 8:
        return "password must be at least 8 characters long."

    return None


class UserCreate(Resource):
    """Create a new user.

    Endpoint:
        POST /api/users

    Request JSON:
        {
            "username": "string",  # 3-20 chars, letters/digits/underscore
            "email": "string",     # valid email format
            "password": "string"   # 8+ characters
        }

    Success (201 Created):
        {
            "id": 1,
            "username": "string",
            "email": "string"
        }

    Error (400 Bad Request):
        {
            "error": "descriptive message"
        }
    """

    def post(self) -> Tuple[Dict[str, Any], int]:
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return {"error": "Invalid JSON payload."}, 400

        validation_error = validate_user_payload(payload)
        if validation_error is not None:
            return {"error": validation_error}, 400

        password_hash = bcrypt.hashpw(
            payload["password"].encode("utf-8"),
            bcrypt.gensalt(),
        ).decode("utf-8")

        new_user = User(
            username=payload["username"],
            email=payload["email"],
            password_hash=password_hash,
        )
        db.session.add(new_user)

        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"error": "Username or email already exists."}, 400

        return new_user.to_dict(), 201


# -----------------------------------------------------------------------------
# 3. Registration code
# -----------------------------------------------------------------------------

api.add_resource(UserCreate, "/api/users")


# -----------------------------------------------------------------------------
# 4. Example curl request
# -----------------------------------------------------------------------------
EXAMPLE_CURL = """
curl -X POST http://localhost:5000/api/users \\
  -H "Content-Type: application/json" \\
  -d '{
        "username": "john_doe",
        "email": "john@example.com",
        "password": "superSecret123"
      }'
""".strip()


# -----------------------------------------------------------------------------
# Tests
# -----------------------------------------------------------------------------


def run_tests() -> None:
    """Exercise the endpoint with Flask's test client."""
    with app.app_context():
        db.drop_all()
        db.create_all()

    client = app.test_client()
    cases: list[tuple[str, dict, int, Union[str, None]]] = [
        (
            "valid create",
            {"username": "john_doe", "email": "john@example.com", "password": "superSecret123"},
            201,
            None,
        ),
        (
            "short username",
            {"username": "ab", "email": "a@example.com", "password": "superSecret123"},
            400,
            "username",
        ),
        (
            "bad email",
            {"username": "valid_user", "email": "not-an-email", "password": "superSecret123"},
            400,
            "email",
        ),
        (
            "short password",
            {"username": "valid_user", "email": "ok@example.com", "password": "short"},
            400,
            "password",
        ),
        (
            "duplicate username",
            {"username": "john_doe", "email": "other@example.com", "password": "superSecret123"},
            400,
            "already exists",
        ),
    ]

    print("Running Part 3, Ex 5 constrained API tests:\n")
    for name, body, expected_status, expected_error_fragment in cases:
        response = client.post("/api/users", json=body)
        payload = response.get_json()
        status_ok = response.status_code == expected_status

        if expected_status == 201:
            shape_ok = (
                isinstance(payload, dict)
                and isinstance(payload.get("id"), int)
                and payload.get("username") == body["username"]
                and payload.get("email") == body["email"]
                and "password" not in payload
            )
            passed = status_ok and shape_ok
        else:
            error_text = str((payload or {}).get("error", ""))
            passed = status_ok and expected_error_fragment in error_text.lower()

        print(
            f"{name:<20} status={response.status_code} "
            f"expected={expected_status} passed={passed} body={payload}"
        )

    print("\nExample curl request:\n")
    print(EXAMPLE_CURL)
    print("\nTest summary: validation, hashing, and response constraints should pass.")


if __name__ == "__main__":
    run_tests()
