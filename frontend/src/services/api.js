
const API_BASE_URL = "http://127.0.0.1:8000";

// Upload resume
export async function uploadResume(file) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(
    `${API_BASE_URL}/resumes/upload`,
    {
      method: "POST",
      body: formData,
    }
  );

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Resume upload failed");
  }

  return response.json();
}

// Match resume with job description
export async function matchResumeText(resumeText, jobDescription) {
  const response = await fetch(
    `${API_BASE_URL}/matching/text-score`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        resume_text: resumeText,
        job_description: jobDescription,
      }),
    }
  );

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Matching failed");
  }

  return response.json();
}

export async function matchCandidateSkills(candidateSkills, requiredSkills) {
  const response = await fetch(
    `${API_BASE_URL}/matching/score`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        candidate_skills: candidateSkills,
        required_skills: requiredSkills,
      }),
    }
  );

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Skill matching failed");
  }

  return response.json();
}
