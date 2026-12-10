from app.app import app


def test_index():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.get_json() == {"service": "devops-ci-app", "version": "1.1.0-naumenko"}


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
