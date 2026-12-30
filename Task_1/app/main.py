import os
from pathlib import Path

import fitz
from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


# 1. Load environment variables

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

INPUT_PRICE = float(os.getenv("INPUT_PRICE_PER_1M", "0"))
OUTPUT_PRICE = float(os.getenv("OUTPUT_PRICE_PER_1M", "0"))

MAX_FILE_SIZE = 5 * 1024 * 1024


# 2. Initialize FastAPI

app = FastAPI(
    title="Resume Analyzer API",
    description="Analyze resumes against job descriptions using Gemini.",
    version="1.0.0"
)


# 3. Initialize Gemini client
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

# 4. Define structured response model

class ResumeAnalysis(BaseModel):
    candidate_name: str
    score: int = Field(ge=0, le=100)
    matched_skills: list[str]
    missing_skills: list[str]
    reasoning: str


# 5. Health endpoint

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "Resume Analyzer API is running"
    }


# 6. Extract text from PDF

def extract_pdf_text(file_bytes):

    try:
        document = fitz.open(stream=file_bytes, filetype="pdf")

        text = "\n".join(
            page.get_text() for page in document
        )

        document.close()

        if not text.strip():
            raise HTTPException(
                status_code=422,
                detail="The uploaded PDF contains no readable text."
            )

        return text

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF file."
        )


# 7. Analyze resume using Gemini

def analyze_resume(resume_text, job_description):

    if not client:
        raise HTTPException(
            status_code=503,
            detail="Gemini API key is not configured."
        )

    system_prompt = """
    You are an expert resume analyzer and recruitment assistant.

    Compare the candidate's resume with the given job description.

    Extract the candidate's name, identify matching skills,
    identify missing skills, and calculate a match score
    between 0 and 100.

    Rules:
    1. Never invent candidate information.
    2. Use 'Unknown' if the candidate name is unavailable.
    3. Only include skills supported by the resume.
    4. Compare skills against the job requirements.
    5. Give a realistic score based on the skill match.
    6. Explain the score in the reasoning field.
    """

    user_prompt = f"""
    RESUME:

    {resume_text}

    JOB DESCRIPTION:

    {job_description}

    Analyze the resume and return the structured result.
    """

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=f"{system_prompt}\n\n{user_prompt}",
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ResumeAnalysis,
                temperature=0
            )
        )

        result = ResumeAnalysis.model_validate_json(response.text)

        usage = response.usage_metadata

        input_tokens = usage.prompt_token_count or 0
        output_tokens = usage.candidates_token_count or 0
        total_tokens = usage.total_token_count or 0

        estimated_cost = (
            input_tokens * INPUT_PRICE / 1_000_000
            + output_tokens * OUTPUT_PRICE / 1_000_000
        )

        return {
            **result.model_dump(),
            "token_usage": {
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": total_tokens
            },
            "estimated_cost": round(estimated_cost, 8)
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Resume analysis failed. Check Gemini API configuration and try again."
        )


# 8. POST analyze endpoint

@app.post("/analyze")
def analyze(
    job_description: str = Form(...),
    resume_text: str = Form(None),
    resume_file: UploadFile = File(None)
):

    # Validate job description

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    # Validate resume input

    if bool(resume_text and resume_text.strip()) == bool(resume_file):
        raise HTTPException(
            status_code=400,
            detail="Provide either a resume PDF or resume text, not both."
        )

    # Process PDF upload

    if resume_file:

        if resume_file.content_type != "application/pdf":
            raise HTTPException(
                status_code=415,
                detail="Only PDF files are allowed."
            )

        file_bytes = resume_file.file.read(MAX_FILE_SIZE + 1)

        if len(file_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size exceeds the 5 MB limit."
            )

        if not file_bytes.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is not a valid PDF."
            )

        resume_content = extract_pdf_text(file_bytes)

    else:
        resume_content = resume_text.strip()

    if len(resume_content) < 20:
        raise HTTPException(
            status_code=422,
            detail="Resume text is too short to analyze."
        )

    # Analyze resume

    return analyze_resume(
        resume_content,
        job_description.strip()
    )
