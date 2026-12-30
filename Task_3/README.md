# Task 3 – Tests and Evaluation

## Overview

This task focuses on testing and evaluating the AI Resume Analyzer application. Pytest and FastAPI TestClient are used to test API functionality with a mocked LLM, while a golden dataset is used to evaluate skill extraction accuracy.

## Objectives

- Write automated tests using pytest and FastAPI TestClient.
- Mock LLM responses to test API behaviour without making actual API calls.
- Test successful responses and different failure scenarios.
- Create a golden dataset containing 8 resumes with expected skills.
- Calculate precision and recall for extracted skills.
- Measure extraction accuracy and average score difference between two runs.
- Improve the prompt to address the biggest weakness.
- Check test coverage.

## Features

### 1. Automated API Testing

Uses pytest and FastAPI TestClient to test the resume analysis API.

The following test cases are covered:

- Successful resume analysis.
- Invalid JSON response followed by a successful retry.
- Empty resume file.
- Unsupported file type.

### 2. Mocked LLM

Mocks LLM responses to perform API testing without depending on actual LLM API calls.

### 3. Golden Dataset

Creates a golden dataset containing 8 resumes with their expected skills. The expected skills are compared with the skills extracted by the AI Resume Analyzer.

### 4. Evaluation Metrics

Evaluates the skill extraction performance using:

- **Precision:** Measures how many extracted skills are correct.
- **Recall:** Measures how many expected skills were successfully extracted.
- **Extraction Accuracy:** Measures the overall correctness of skill extraction.
- **Average Score Difference:** Measures the average difference in scores between two evaluation runs.

### 5. Prompt Improvement

Identifies the biggest weakness in the initial skill extraction results and improves the prompt to achieve better performance.

Compares the evaluation results before and after prompt improvement.

### 6. Test Coverage

Uses pytest-cov to measure how much of the application code is covered by automated tests.

## Evaluation Results

The evaluation is performed using 8 resumes from the golden dataset.

| Metric | Before Prompt Improvement | After Prompt Improvement |
|---|---:|---:|
| Precision | [Result] | [Result] |
| Recall | [Result] | [Result] |
| Extraction Accuracy | [Result] | [Result] |
| Average Score Difference | [Result] | [Result] |

*Note: Replace the placeholders with actual evaluation results.*

## Test Results

| Test Case | Expected Result | Status |
|---|---|---|
| Successful resume analysis | Valid analysis response | Pass |
| Invalid JSON followed by success | Retry and return valid response | Pass |
| Empty resume file | Reject empty file | Pass |
| Unsupported file type | Reject invalid file type | Pass |

## Test Coverage

Test coverage is checked using pytest-cov to identify untested parts of the application.

**Coverage:** [Add actual coverage percentage]%

## Concepts Covered

- Pytest
- FastAPI TestClient
- Mocking LLM Responses
- Automated API Testing
- Golden Dataset
- Precision and Recall
- Extraction Accuracy
- Prompt Engineering
- Test Coverage

## Conclusion

This task demonstrates how to test and evaluate an AI Resume Analyzer using automated testing, mocked LLM responses, and a golden dataset. It also demonstrates how prompt improvements can enhance skill extraction performance and how test coverage helps identify untested code.