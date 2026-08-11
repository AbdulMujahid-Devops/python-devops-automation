from src.healthcheck import check


def test_invalid_url_returns_false():
    assert check("http://127.0.0.1:1") is False
