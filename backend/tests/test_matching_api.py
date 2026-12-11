
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_text_matching_api():
    response = client.post(
        "/matching/text-score",
        json={
            "resume_text": (
                "Python developer skilled in SQL, "
                "FastAPI and machine learning."
            ),
            "job_description": (
                "Looking for a Python developer with "
                "SQL, FastAPI and machine learning skills."
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == (
        "Resume and job description comparison completed"
    )

    assert (
        0 <= data["matching_results"]["similarity_percentage"] <= 100
    )


def test_text_matching_api_missing_fields():
    response = client.post(
        "/matching/text-score",
        json={
            "resume_text": "Python developer"
        }
    )

    assert response.status_code == 422
