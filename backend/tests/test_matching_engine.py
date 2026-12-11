
from app.services.matching_engine import match_candidate_skills


def test_match_percentage():
    result = match_candidate_skills(
        ["Python", "Java", "SQL", "Machine Learning"],
        ["Python", "SQL", "FastAPI", "Machine Learning"]
    )

    assert result["match_percentage"] == 75.0


def test_missing_skills():
    result = match_candidate_skills(
        ["Python", "SQL"],
        ["Python", "SQL", "FastAPI"]
    )

    assert result["missing_skills"] == ["fastapi"]


def test_case_insensitive_matching():
    result = match_candidate_skills(
        ["PYTHON", "SQL"],
        ["python", "sql"]
    )

    assert result["match_percentage"] == 100.0


def test_empty_required_skills():
    result = match_candidate_skills(
        ["Python", "Java"],
        []
    )

    assert result["match_percentage"] == 0.0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []

from app.services.matching_engine import calculate_text_similarity


def test_text_similarity_returns_valid_percentage():
    result = calculate_text_similarity(
        "Python developer skilled in SQL and machine learning",
        "Python developer required with SQL and machine learning"
    )

    assert 0 <= result["similarity_percentage"] <= 100


def test_identical_text_similarity():
    text = "Python SQL machine learning FastAPI"

    result = calculate_text_similarity(text, text)

    assert result["similarity_percentage"] == 100.0


def test_unrelated_text_similarity():
    result = calculate_text_similarity(
        "Python developer with SQL experience",
        "Gardening flowers plants and agriculture"
    )

    assert result["similarity_percentage"] < 50
