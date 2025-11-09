import main
def test_home():
    client = main.app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b"Hello" in response.data