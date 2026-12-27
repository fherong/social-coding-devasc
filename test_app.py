from app import app


def test_health_endpoint():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_version_endpoint():
    client = app.test_client()
    res = client.get("/version")
    assert res.status_code == 200
    assert "version" in res.get_json()


def test_team_endpoint():
    client = app.test_client()
    res = client.get("/team")
    assert res.status_code == 200
    assert isinstance(res.get_json()["members"], list)