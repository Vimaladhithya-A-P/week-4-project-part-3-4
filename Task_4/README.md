# AI Resume Analyzer

## Purpose
Compares a resume (PDF or text) with a job description and returns matched skills, missing skills, a score and reasoning. It assists a recruiter; it must not make hiring decisions.

## Architecture
Client -> FastAPI (validation, request id) -> PyMuPDF (PDF text) -> Gemini (structured JSON, timeout, retry) -> Pydantic validation -> response with token usage and cost

## Setup and run
Run these inside the code folder (bonus_batch_and_video).
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # add your GEMINI_API_KEY
    uvicorn app.main:app --reload

API docs: http://127.0.0.1:8000/docs

## Example
    curl -X POST http://127.0.0.1:8000/analyze \
      -F "job_description=Python, FastAPI, Docker" -F "resume_file=@resume.pdf;type=application/pdf"

Batch (up to 10 files, at most 3 LLM calls at once by default):

    curl -X POST http://127.0.0.1:8000/analyze-batch -F "job_description=Python, Docker" \
      -F "resume_files=@a.pdf;type=application/pdf" -F "resume_files=@b.pdf;type=application/pdf"

## Tests and evaluation
    pytest --cov=app --cov-report=term-missing
    python -m eval.evaluate          # real API calls: 32 plus any retries

## Limitations
- Scanned (image only) PDFs are rejected; there is no OCR.
- The token limit is an estimate (4 characters per token).
- The LLM can miss or wrongly match skills, and scores can vary between runs.
- The golden set is small (8 short resumes), so its numbers are only indicative.
- No authentication or per-user rate limiting.

## Fairness note
The v2 prompt tells the model to ignore name, gender, age, religion, caste, address, photo and college. This lowers the risk of bias but does not guarantee it: the model still sees that text. A human must review every result.
