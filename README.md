 Smart Resume Analyzer
 
A full-stack web application that analyzes resumes using Gemini LLM and provides instant feedback and improvement suggestions. Built with React, FastAPI, and Docker, this tool helps job seekers refine their resumes with AI-powered insights.

 Features
PDF Resume Upload — Upload any `.pdf` resume for analysis
Resume Parsing— Extracts key fields like name, email, skills, experience, and education
LLM Analysis — Uses Gemini to evaluate resume quality and suggest improvements
Error Handling— Graceful handling of empty files, malformed resumes, and LLM failures
Structured Output** — Displays extracted data and LLM feedback in clean UI cards

Tech Stack

| Frontend | Backend | AI Integration | DevOps |
React    | FastAPI | Gemini LLM     | Docker |
| Vite     | Python  | Prompt Engineering | Railway / Render |
| Axios    | Uvicorn |                | GitHub |


Local Setup Instructions

 1. Clone the Repository

```bash
git clone https://github.com/Dhivyabj/Smart-resume-analyzer.git
cd Smart-resume-analyzer

Create .env Files
Create a .env file in both frontend/ and backend/ folders:
frontend/.env
VITE_API_URL=http://localhost:8000


backend/.env
GEMINI_API_KEY=your-api-key-here


Future Enhancements
-  Resume scoring system
-  Export analysis as PDF
-  User login and resume history
-  Multi-language support










