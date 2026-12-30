
# Task 1 - Resume Analyzer API

## Overview

A Resume Analyzer API built using FastAPI and OpenAI.
It compares candidate resumes with job descriptions and
returns structured analysis results.

## Features

- Upload resume as PDF or provide resume text.
- Compare resume with job description.
- Calculate resume matching score.
- Identify matched and missing skills.
- Validate PDF file type and size.
- Secure API key using environment variables.
- Return token usage and estimated API cost.
- Health check endpoint.
- Interactive Swagger documentation.

## Technologies

- Python
- FastAPI
- OpenAI API
- Pydantic
- PyMuPDF
- python-dotenv

## Installation

Install the required packages:

pip install -r requirements.txt

## Environment Variables

Create a .env file:

OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4o-mini
INPUT_PRICE_PER_1M=0
OUTPUT_PRICE_PER_1M=0

Update the pricing values according to the selected model.

## Run the Server

uvicorn src.app:app --reload

## API Endpoints

### GET /health

Checks whether the API server is running.

### POST /analyze

Accepts a resume PDF or resume text and a job description.

Returns:
- Candidate name
- Matching score
- Matched skills
- Missing skills
- Reasoning
- Token usage
- Estimated cost

## API Documentation

Open the following URL:

http://127.0.0.1:8000/docs

Use Swagger UI to test the API.

## Project Structure

Task_1/
    src/
        __init__.py
        app.py
    .env
    .gitignore
    requirements.txt
    README.md
