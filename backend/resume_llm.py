import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from io import BytesIO
from pdfminer.high_level import extract_text
import json  
import traceback

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(model="models/gemini-1.5-flash-latest", google_api_key=api_key)

def extract_resume_data(text):
    prompt = PromptTemplate.from_template("""
    Act as an expert HR recruiter. Extract structured data from this resume text.
    Return only a JSON object with this schema:
    {{
        "name": "...",
        "email": "...",
        "phone": "...",
        "core_skills": [...],
        "soft_skills": [...],
        "experience": "...",
        "education": "..."
    }}

    If the resume text is unclear or incomplete, return:
    {
      "error": "Resume content insufficient for analysis"
    }                                                                             
    Resume Text:
    {resume_text}
    """)
    formatted_prompt = prompt.format(resume_text=text)
    response = llm.invoke(formatted_prompt).content
    
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        print("Failed to parse Gemini response.")
        return {"error": "Gemini returned invalid or empty JSON",
                "raw_response": response.strip()
        }




def analyze_resume(data):
    prompt = PromptTemplate.from_template("""
    Act as a career coach. Based on this resume data, provide a critical analysis.
    Return a JSON object with:
    {{
        "resume_rating": 1-10,
        "improvement_areas": "...",
        "upskill_suggestions": [...]
    }}
    If the resume data is unclear or incomplete, return:
    {
      "error": "Resume data insufficient for analysis"
    }                                         
    Resume Data:
    {resume_json}
    """)
    formatted_prompt = prompt.format(resume_json=str(data))
    response = llm.invoke(formatted_prompt).content

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        print("Failed to parse Gemini response.")

        return {"error": "Gemini returned invalid or empty JSON",
                "raw_response": response
        }
 
    


@app.post("/api/upload")
async def upload_resume(file: UploadFile = File(...)):
    try:
        # Read PDF content
        contents = await file.read()
        resume_text = extract_text(BytesIO(contents))
        

        # Step 1: Extract structured data
        extracted = extract_resume_data(resume_text)

        # Step 2: Analyze resume
        analysis = analyze_resume(extracted)

        return JSONResponse(content={
            "extracted_data": extracted,
            "llm_analysis": analysis
        })

    except Exception as e:
        return JSONResponse(status_code=400, content={"detail": "Your error message here"})

