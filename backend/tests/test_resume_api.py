
from io import BytesIO

from docx import Document
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def create_test_resume():
    document = Document()

    document.add_paragraph(
        "Name: Test Candidate"
    )

    document.add_paragraph(
        "Email: test@example.com"
    )

    document.add_paragraph(
        "Phone: 9876543210"
    )

    document.add_paragraph(
        "Skills: Python, Java, SQL, Machine Learning"
    )

    document.add_paragraph(
        "Education: B.Tech"
    )

    document.add_paragraph(
        "Experience: 2 years experience"
    )

    file_buffer = BytesIO()
    document.save(file_buffer)
    file_buffer.seek(0)

    return file_buffer


def test_resume_upload_success():

    resume = create_test_resume()

    response = client.post(
        "/resumes/upload",
        files={
            "file": (
                "sample_resume.docx",
                resume,
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["text_extracted"] is True
    assert data["candidate_information"]["email"] == "test@example.com"
    assert "Python" in data["candidate_information"]["skills"]


def test_resume_upload_invalid_file():

    response = client.post(
        "/resumes/upload",
        files={
            "file": (
                "sample.txt",
                b"This is not a resume",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400
