from app import app


def test_index():
    client = app.test_client()
    r = client.get("/")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_users():
    client = app.test_client()
    r = client.get("/users")
    assert r.status_code == 200
    assert len(r.get_json()) >= 1
