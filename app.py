"""Main Flask application for svc-provenance."""
from __future__ import annotations

from typing import Final

from flask import Flask, Response, jsonify, request

app = Flask(__name__)

_USERS: Final[list[dict]] = [
    {"id": 1, "name": "Ada",  "email": "ada@example.com"},
    {"id": 2, "name": "Alan", "email": "alan@example.com"},
]


@app.get("/")
def index() -> Response:
    return jsonify({"service": "svc-provenance", "status": "ok"})


@app.get("/users")
def list_users() -> Response:
    return jsonify(_USERS)


@app.get("/users/<int:user_id>")
def get_user(user_id: int) -> Response:
    for u in _USERS:
        if u["id"] == user_id:
            return jsonify(u)
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    app.run(debug=False)
