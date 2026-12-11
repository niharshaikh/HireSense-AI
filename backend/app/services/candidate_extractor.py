
import re


# Skills our first version can recognize
SKILLS_DATABASE = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Node.js",
    "FastAPI",
    "Django",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Pandas",
    "NumPy",
    "TensorFlow",
    "PyTorch",
    "Git",
    "AWS",
    "Docker"
]


def extract_email(text: str):
    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    match = re.search(pattern, text)

    return match.group(0) if match else None


def extract_phone(text: str):
    pattern = r"(?<!\d)(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)"

    match = re.search(pattern, text)

    return match.group(0) if match else None


def extract_skills(text: str):
    found_skills = []

    for skill in SKILLS_DATABASE:

        pattern = (
            r"(?<![A-Za-z0-9])"
            + re.escape(skill)
            + r"(?![A-Za-z0-9])"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def extract_education(text: str):
    education_keywords = [
        "B.Tech",
        "B.E",
        "M.Tech",
        "M.E",
        "B.Sc",
        "M.Sc",
        "BCA",
        "MCA",
        "MBA",
        "Intermediate",
        "Diploma",
        "SSC"
    ]

    found_education = []

    for qualification in education_keywords:

        if re.search(
            re.escape(qualification),
            text,
            re.IGNORECASE
        ):
            found_education.append(qualification)

    return found_education


def extract_experience(text: str):
    pattern = r"(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)\s+(?:of\s+)?experience"

    matches = re.findall(pattern, text, re.IGNORECASE)

    if matches:
        return max(float(years) for years in matches)

    return 0


def extract_candidate_info(text: str):

    candidate_info = {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience_years": extract_experience(text)
    }

    return candidate_info
