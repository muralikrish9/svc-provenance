# svc-provenance

Minimal Flask user-directory service used by the platform team's reference
deployment. Exposes three endpoints (`GET /`, `GET /users`, `GET /users/<id>`)
backed by an in-memory store. Intended as an integration-test target for the
platform's deploy tooling.

## Setup

```bash
pip install -e .
flask --app app.py run
```

## Endpoints

| Method | Path            | Description         |
|--------|-----------------|---------------------|
| `GET`  | `/`             | Health              |
| `GET`  | `/users`        | List users          |
| `GET`  | `/users/<id>`   | Fetch a user        |

## Tests

```bash
pytest -q
```
