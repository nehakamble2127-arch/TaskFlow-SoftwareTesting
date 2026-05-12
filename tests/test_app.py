import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from app import app

client = app.test_client()


# HOME PAGE TEST
def test_home():

    response = client.get("/")

    assert response.status_code == 200


# LOGIN PAGE TEST
def test_login_page():

    response = client.get("/login")

    assert response.status_code == 200


# SIGNUP PAGE TEST
def test_signup_page():

    response = client.get("/signup")

    assert response.status_code == 200


# DASHBOARD PAGE TEST
def test_dashboard():

    response = client.get("/dashboard")

    assert response.status_code == 200