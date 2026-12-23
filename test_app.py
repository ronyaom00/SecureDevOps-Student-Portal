
import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Portal" in response.data


def test_students_page(client):
    response = client.get("/students")
    assert response.status_code == 200
    assert b"Ali" in response.data


def test_student_grades(client):
    response = client.get("/grades/4821")
    assert response.status_code == 200
    assert b"Ali" in response.data


def test_unknown_student(client):
    response = client.get("/grades/9999")
    assert response.status_code == 404
