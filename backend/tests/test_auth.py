def test_register_user_success(client):
    response = client.post(
        "/auth/register",
        json={"email": "new@example.com", "password": "Pass123!", "full_name": "New User"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "new@example.com"

def test_register_duplicate_email(client, test_user):
    response = client.post(
        "/auth/register",
        json={"email": test_user.email, "password": "Pass123!", "full_name": "Duplicate User"}
    )
    assert response.status_code == 400

def test_login_success(client, test_user):
    response = client.post(
        "/auth/login",
        data={"username": test_user.email, "password": "testpassword123"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_invalid_credentials(client):
    response = client.post(
        "/auth/login",
        data={"username": "wrong@example.com", "password": "wrongpassword"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 401