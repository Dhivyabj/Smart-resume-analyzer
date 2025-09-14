from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import pdfplumber, io, sqlite3
from dotenv import load_dotenv
import os
from models import init_db
from resume_llm import extract_resume_data, analyze_resume

# Load environment variables and initialize DB
load_dotenv()
init_db()

app = FastAPI()

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/upload")
async def upload_resume(file: UploadFile = File(...)):
    try:
        # Read and extract text from PDF
        contents = await file.read()
        with pdfplumber.open(io.BytesIO(contents)) as pdf:
            text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())

        if not text:
            raise HTTPException(status_code=400, detail="No readable text found in PDF.")

        # Gemini-powered resume parsing and analysis
        extracted = extract_resume_data(text)
        analysis = analyze_resume(extracted)

        # Save to SQLite
        conn = sqlite3.connect("resumes.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO resumes (filename, uploaded_at, name, email, phone, extracted_data, llm_analysis)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            file.filename,
            datetime.now().isoformat(),
            extracted.get("name"),
            extracted.get("email"),
            extracted.get("phone"),
            str(extracted),
            str(analysis)
        ))
        conn.commit()
        conn.close()

        # Return structured response
        return {
            "filename": file.filename,
            "extracted_data": extracted,
            "llm_analysis": analysis
        }

    except Exception as e:
        print("Upload error:", e)
        raise HTTPException(status_code=500, detail=str(e))