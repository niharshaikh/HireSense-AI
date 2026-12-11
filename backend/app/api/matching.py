
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.matching_engine import match_candidate_skills

router = APIRouter()


class MatchingRequest(BaseModel):
    candidate_skills: list[str]
    required_skills: list[str]


@router.post("/score")
def calculate_match(request: MatchingRequest):

    result = match_candidate_skills(
        request.candidate_skills,
        request.required_skills
    )

    return {
        "message": "Candidate skill matching completed",
        "matching_results": result
    }

class TextMatchingRequest(BaseModel):
    resume_text: str
    job_description: str

@router.post("/text-score")
def calculate_text_match(request: TextMatchingRequest):

    from app.services.matching_engine import calculate_text_similarity

    result = calculate_text_similarity(
        request.resume_text,
        request.job_description
    )

    return {
        "message": "Resume and job description comparison completed",
        "matching_results": result
    }
