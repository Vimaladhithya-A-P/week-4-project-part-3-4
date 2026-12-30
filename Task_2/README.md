# Task 2 – Error Handling and Timeouts

## Overview

This project implements error handling and timeout management for an LLM-powered resume analysis application using Python and FastAPI.

The application handles different failure scenarios and returns appropriate HTTP status codes with user-friendly error messages.

## Objectives

- Handle LLM errors such as timeouts, rate limits, and invalid JSON responses.
- Implement retry logic for temporary LLM failures.
- Set a timeout for LLM API calls.
- Reject resumes exceeding the specified token limit with HTTP 413.
- Implement basic logging with a unique request ID.
- Test five failure scenarios manually.

## Features

### 1. Error Handling
Handles different LLM failures and returns appropriate HTTP status codes.

### 2. Retry Mechanism
Retries temporary failures such as timeouts and rate limits.

### 3. Timeout Management
Sets a maximum waiting time for LLM API responses to prevent requests from hanging indefinitely.

### 4. Resume Token Limit
Checks the resume token count and rejects files exceeding the configured limit with HTTP 413 (Payload Too Large).

### 5. Request Logging
Generates a unique request ID and logs important request and error information for debugging.

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 413 | Resume exceeds the allowed token limit. |
| 502 | LLM returns an invalid response or an upstream error occurs. |
| 503 | LLM service is temporarily unavailable or a timeout occurs. |

## Manual Testing Results

The following table documents five manually tested failure scenarios.

| Failure case | Status code | Message |
|---|---:|---|
| LLM timeout | 503 | LLM request timed out. Please try again. |
| Rate limit exceeded | 503 | LLM service is temporarily busy. Please try again later. |
| Invalid JSON response | 502 | Invalid response received from the LLM. |
| Resume exceeds token limit | 413 | Resume exceeds the allowed token limit. |
| LLM API failure | 502 | Resume analysis failed. Please try again. |

## Concepts Covered

- API Error Handling
- HTTP Status Codes
- API Timeouts
- Retry Mechanism
- Token Limits
- Request Logging
- Unique Request IDs

## Conclusion

This task demonstrates how to handle LLM API failures, manage request timeouts, enforce token limits, and maintain logs using request IDs. These implementations improve API reliability, debugging, and error management.