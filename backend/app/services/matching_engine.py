
def match_candidate_skills(
    candidate_skills: list,
    required_skills: list
):
    candidate_set = {
        skill.lower() for skill in candidate_skills
    }

    required_set = {
        skill.lower() for skill in required_skills
    }

    if not required_set:
        return {
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0.0
        }

    matched_skills = sorted(candidate_set & required_set)
    missing_skills = sorted(required_set - candidate_set)

    match_percentage = (
        len(matched_skills) / len(required_set)
    ) * 100

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_text_similarity(
    resume_text: str,
    job_description: str
):
    """
    Calculate similarity between resume text
    and job description using TF-IDF and cosine similarity.
    """

    documents = [
        resume_text,
        job_description
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_score = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return {
        "similarity_percentage": round(
            similarity_score * 100, 2
        )
    }
