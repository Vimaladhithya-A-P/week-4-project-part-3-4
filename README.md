# AI Resume Analyzer

## 1. Project Overview

The AI Resume Analyzer is an LLM-powered application that evaluates resumes against a given Job Description (JD) using the Gemini API.

It extracts candidate information, identifies matching and missing skills, calculates a resume matching score, and provides reasoning.

The application is developed using Python and FastAPI, with input validation, error handling, testing, and evaluation.

## 2. Features

- Upload resumes in PDF format.
- Analyze resumes against Job Descriptions.
- Extract candidate information and skills.
- Identify matched and missing skills.
- Generate matching scores and reasoning.
- Calculate token usage and estimated API cost.
- Handle API errors, timeouts, and retries.
- Validate file types, sizes, and token limits.
- Automated testing using Pytest.
- Evaluate skill extraction using precision and recall.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| FastAPI | API development |
| Gemini API | Resume analysis |
| PyMuPDF | PDF text extraction |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Python-dotenv | Environment variables |

## 4. Application Workflow

1. Upload a resume and provide a Job Description.
2. Validate the input and extract resume text.
3. Send the resume and Job Description to Gemini.
4. Generate structured analysis results.
5. Calculate the matching score and reasoning.
6. Return the results, token usage, and estimated cost.

## 5. Installation and Setup

**Step 1: Clone the repository**

```bash
git clone <repository-url>
cd resume-analyzer
```

**Step 2: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 3: Configure environment variables**

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Add the same variable to `.env.example` with a placeholder value.

Never commit the actual `.env` file to GitHub.

## 6. Running the Application

Start the FastAPI server:

```bash
uvicorn src.app:app --reload
```

Application URL: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check application health |
| POST | `/analyze` | Analyze resume against JD |

**Example API Request:**

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "file=@resume.pdf" \
  -F "job_description=Python Developer with FastAPI and SQL skills"
```

**Example Response:**

```json
{
  "candidate_name": "John",
  "score": 78,
  "matched_skills": ["Python", "FastAPI", "SQL"],
  "missing_skills": ["Docker"],
  "reasoning": "Strong Python skills but lacks Docker experience."
}
```

*Note: Example response only. Actual results depend on the resume and Job Description.*

## 8. Error Handling and Timeouts

The application handles failures using appropriate HTTP status codes.

| Failure Case | Status Code | Message |
|---|---:|---|
| Invalid file type | 400 | Unsupported file type |
| Empty resume | 400 | Resume file is empty |
| Token limit exceeded | 413 | Resume exceeds token limit |
| LLM timeout | 503 | AI service request timed out |
| API rate limit | 503 | AI service rate limit exceeded |
| Invalid JSON | 502 | Unable to process AI response |
| LLM failure | 502 | Resume analysis failed |

Additional handling includes retries, timeouts, friendly error messages, and request ID-based logging.

## 9. Testing and Evaluation

Automated tests are performed using Pytest and FastAPI TestClient.

**Test scenarios:**
- Successful API response with mocked LLM.
- Invalid JSON followed by successful retry.
- Empty resume file.
- Unsupported file type.
- API failure handling.

**Skill Extraction Evaluation:**

A golden dataset of 8 resumes is used to compare expected and extracted skills.

Evaluation metrics:
- Precision
- Recall
- Extraction accuracy
- Average score difference between two runs

Prompt improvements are made to address the biggest weakness, and results are compared before and after improvement.

**Example target values from the assignment:**

| Metric | Before | After |
|---|---:|---:|
| Precision | 0.91 | 0.93 |
| Recall | 0.84 | 0.89 |

*These are example values, not actual evaluation results.*

Test coverage is also checked.

## 10. Limitations and Fairness

**Limitations:**
- AI-generated results may be inaccurate.
- Resume formatting can affect text extraction.
- Skill matching depends on the Job Description.
- Scores are estimates, not guaranteed measures of candidate ability.

**Fairness:**
- Focus on job-related skills and qualifications.
- Avoid using demographic information for scoring.
- Include human review in recruitment decisions.
- Do not rely solely on AI-generated scores.

## 11. Demo Presentation

The five-minute demo includes:

1. Starting the FastAPI application.
2. Uploading a sample resume.
3. Entering a Job Description.
4. Showing structured output and matching score.
5. Explaining the reasoning.
6. Demonstrating one failure case.
7. Discussing limitations and fairness.

**Frequently Asked Questions**

**Can it be wrong?**

Yes. The LLM may generate inaccurate results or miss relevant skills. Human review is necessary.

**How do you stop bias?**

The system focuses on job-related qualifications and includes human oversight. However, bias cannot be completely eliminated.

## 12. Conclusion

The AI Resume Analyzer demonstrates the integration of Large Language Models with FastAPI for resume analysis.

The project covers API development, error handling, automated testing, skill extraction evaluation, prompt improvement, and responsible AI practices.