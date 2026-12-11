\# HireSense AI – Intelligent Recruitment \& Resume Analysis Platform



HireSense AI is an AI-powered recruitment support platform designed to analyze resumes, extract candidate information, and compare candidate skills with job descriptions.



\## Features



\- Resume upload (PDF and DOCX)

\- Resume text extraction

\- Candidate information extraction

\- Skill identification

\- Named entity recognition using spaCy

\- Resume and job description matching

\- Text similarity scoring using TF-IDF and cosine similarity

\- REST API built with FastAPI

\- React-based frontend dashboard



\## Technology Stack



\*\*Frontend\*\*

\- React

\- Vite

\- HTML

\- CSS

\- JavaScript



\*\*Backend\*\*

\- Python

\- FastAPI

\- Uvicorn

\- spaCy

\- Scikit-learn

\- PyMuPDF

\- python-docx



\*\*Testing\*\*

\- Pytest

\- HTTPX



\## Project Structure



```text

HireSense-AI/

├── backend/

│   ├── app/

│   │   ├── api/

│   │   ├── core/

│   │   ├── ml/

│   │   ├── models/

│   │   ├── schemas/

│   │   └── services/

│   ├── tests/

│   ├── requirements.txt

│   └── build.sh

├── frontend/

│   ├── src/

│   └── package.json

├── .gitignore

└── README.md

```



\## Running the Project Locally



\### 1. Start the Backend



Open PowerShell in the backend folder:



```powershell

cd backend

python -m uvicorn app.main:app --reload

```



Backend API: http://127.0.0.1:8000/



API documentation: http://127.0.0.1:8000/docs



\### 2. Start the Frontend



Open a second terminal:



```powershell

cd frontend

npm install

npm run dev

```



Frontend: http://localhost:5173/



\## Project Status



This project is under development. Current functionality includes resume parsing, candidate information extraction, and resume-to-job-description matching.



Database integration, authentication, and additional production-ready features are planned for future development.



\## Important Note



The matching score represents textual similarity and skill overlap. It should not be treated as an automated hiring decision.



\## Author



\*\*Shaik Khairun Nihar\*\*



GitHub: https://github.com/niharshaikh

