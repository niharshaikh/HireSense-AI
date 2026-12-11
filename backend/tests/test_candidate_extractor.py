from app.services.candidate_extractor import (
    extract_email,
    extract_phone,
    extract_skills,
    extract_education,
    extract_experience
)


def test_extract_email():
    assert extract_email("Contact: test@example.com") == "test@example.com"


def test_extract_phone():
    assert extract_phone("Phone: 9876543210") == "9876543210"


def test_extract_skills():
    result = extract_skills("Python, Java and Machine Learning")
    assert "Python" in result
    assert "Java" in result
    assert "Machine Learning" in result


def test_extract_education():
    result = extract_education("I completed B.Tech")
    assert "B.Tech" in result


def test_extract_experience():
    assert extract_experience("2 years experience") == 2.0


def test_extract_email_when_missing():
    assert extract_email("No email provided") is None


def test_extract_phone_when_missing():
    assert extract_phone("No phone provided") is None


def test_extract_skills_when_missing():
    assert extract_skills("I am a fresher") == []


def test_extract_experience_when_missing():
    assert extract_experience("Fresher with no experience") == 0
