
import { useState } from 'react'
import './App.css'
import {
  uploadResume,
  matchResumeText,
  matchCandidateSkills
} from './services/api'

function App() {
  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [resumeText, setResumeText] = useState('')
  const [jobDescription, setJobDescription] = useState('')
  const [matchResult, setMatchResult] = useState(null)
  const [matchingLoading, setMatchingLoading] = useState(false)
  const [matchingError, setMatchingError] = useState('')
 const [candidateSkills, setCandidateSkills] = useState('')
 const [requiredSkills, setRequiredSkills] = useState('')
 const [skillMatchResult, setSkillMatchResult] = useState(null)
 const [skillMatchingLoading, setSkillMatchingLoading] = useState(false)
 const [skillMatchingError, setSkillMatchingError] = useState('')
  async function handleUpload() {
    if (!file) {
      setError('Please select a resume first.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const data = await uploadResume(file)
      setResult(data)
      setResumeText(data.extracted_text || '')
      const extractedSkills = data.candidate_information?.skills

setCandidateSkills(
  Array.isArray(extractedSkills)
    ? extractedSkills.join(', ')
    : ''
)
      setMatchResult(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }
  
async function handleMatching() {
  if (!resumeText.trim() || !jobDescription.trim()) {
    setMatchingError('Please enter both resume text and job description.')
    return
  }

  setMatchingLoading(true)
  setMatchingError('')
  setMatchResult(null)

  try {
    const data = await matchResumeText(resumeText, jobDescription)
    setMatchResult(data)
  } catch (err) {
    setMatchingError(err.message)
  } finally {
    setMatchingLoading(false)
  }
}
 async function handleSkillMatching() {
  if (!candidateSkills.trim() || !requiredSkills.trim()) {
    setSkillMatchingError('Please enter both candidate skills and required skills.')
    return
  }

  setSkillMatchingLoading(true)
  setSkillMatchingError('')
  setSkillMatchResult(null)

  try {
    const candidateSkillsArray = candidateSkills
      .split(',')
      .map(skill => skill.trim())
      .filter(Boolean)

    const requiredSkillsArray = requiredSkills
      .split(',')
      .map(skill => skill.trim())
      .filter(Boolean)

    const data = await matchCandidateSkills(
      candidateSkillsArray,
      requiredSkillsArray
    )

    setSkillMatchResult(data)
  } catch (err) {
    setSkillMatchingError(err.message)
  } finally {
    setSkillMatchingLoading(false)
  }
}
  return (
    <div className="app">
      <aside className="sidebar">
        <h2 className="logo">HireSense<span> AI</span></h2>
        <p className="menu-label">MAIN MENU</p>

        <nav>
          <a className="active">▦ Dashboard</a>
          <a>📄 Resume Analysis</a>
          <a>👥 Candidates</a>
          <a>💼 Job Descriptions</a>
          <a>📊 Reports</a>
        </nav>

        <div className="sidebar-bottom">
          <a>⚙ Settings</a>
          <a>❔ Help & Support</a>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h2>Dashboard</h2>
            <p>Welcome to your recruitment intelligence workspace.</p>
          </div>
          <div className="profile">Admin 👤</div>
        </header>

        <section className="welcome">
          <h1>Recruit smarter with HireSense AI.</h1>
          <p>Analyze resumes, discover skills and match candidates with job requirements.</p>

          <input
            type="file"
            accept=".pdf,.docx"
            onChange={(e) => {
              setFile(e.target.files[0])
              setError('')
              setResult(null)
            }}
          />

          <button onClick={handleUpload} disabled={loading}>
            {loading ? 'Uploading...' : 'Upload Resume'}
          </button>

          {file && <p>Selected: {file.name}</p>}
          {error && <p>{error}</p>}
        </section>
          
<section className="recent-section matching-section">
  <h2>AI Job Matching</h2>
  <p>Compare a resume with a job description.</p>

  <div className="matching-form">
    <label>Candidate Resume Text</label>
    <textarea
      placeholder="Paste the extracted resume text here..."
      value={resumeText}
      onChange={(e) => setResumeText(e.target.value)}
      rows={7}
    />

    <label>Job Description</label>
    <textarea
      placeholder="Paste the job description here..."
      value={jobDescription}
      onChange={(e) => setJobDescription(e.target.value)}
      rows={7}
    />

    <button onClick={handleMatching} disabled={matchingLoading}>
      {matchingLoading ? 'Analyzing...' : 'Analyze Job Match'}
    </button>

    {matchingError && <p>{matchingError}</p>}

    
{matchResult && (
  <div className="match-result">
    <h3>Job Matching Analysis</h3>

    <h2>{matchResult.matching_results.similarity_percentage}%</h2>

    <p>Resume and Job Description Similarity</p>

    <p>
      This score represents textual similarity,
      not a hiring recommendation.
    </p>
  </div>
)}

  </div>
</section>
<section className="recent-section matching-section">
  <h2>Skill Matching</h2>
  <p>Compare candidate skills with the skills required for a job.</p>

  <div className="matching-form">
    <label>Candidate Skills</label>
    <textarea
      placeholder="Example: Python, SQL, FastAPI, Machine Learning"
      value={candidateSkills}
      onChange={(e) => setCandidateSkills(e.target.value)}
      rows={4}
    />

    <label>Required Job Skills</label>
    <textarea
      placeholder="Example: Python, SQL, React, Communication"
      value={requiredSkills}
      onChange={(e) => setRequiredSkills(e.target.value)}
      rows={4}
    />

    <button
      onClick={handleSkillMatching}
      disabled={skillMatchingLoading}
    >
      {skillMatchingLoading ? 'Checking Skills...' : 'Compare Skills'}
    </button>

    {skillMatchingError && <p>{skillMatchingError}</p>}

    {skillMatchResult && (
  <div className="match-result">
    <h3>Skill Matching Result</h3>

    <h2>
      {skillMatchResult.matching_results.match_percentage}%
    </h2>

    <p>Candidate Skill Match</p>

    <p>
      Matched Skills: {
        skillMatchResult.matching_results.matched_skills.join(', ')
      }
    </p>

    <p>
  Missing Skills: {
    skillMatchResult.matching_results.missing_skills.length > 0
      ? skillMatchResult.matching_results.missing_skills.join(', ')
      : 'None'
  }
</p>
  </div>
)}
  </div>
</section>

        {result && (
          <section className="recent-section">
            <h2>Resume Analysis Result</h2>
            <pre>{JSON.stringify(result, null, 2)}</pre>
          </section>
        )}

        <section className="stats">
          <div className="stat-card">
            <p>Total Resumes</p>
            <h2>0</h2>
            <small>Resumes uploaded</small>
          </div>
          <div className="stat-card">
            <p>Jobs Created</p>
            <h2>0</h2>
            <small>Job descriptions</small>
          </div>
          <div className="stat-card">
            <p>Candidates</p>
            <h2>0</h2>
            <small>Profiles analyzed</small>
          </div>
          <div className="stat-card">
            <p>Average Match</p>
            <h2>--</h2>
            <small>Matching score</small>
          </div>
        </section>

        <section className="recent-section">
          <h2>Recent Resume Analysis</h2>
          <div className="empty-state">
            <div className="empty-icon">📄</div>
            <h3>No resumes analyzed yet</h3>
            <p>Upload your first resume to start analyzing candidates.</p>
          </div>
        </section>
      </main>
    </div>
  )
}

export default App
