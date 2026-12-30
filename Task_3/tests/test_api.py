import json
from types import SimpleNamespace as NS
from unittest.mock import MagicMock

import fitz, httpx, pytest
from fastapi.testclient import TestClient
from google.genai import errors

from app import main

api = TestClient(main.app)
GOOD = json.dumps({"candidate_name": "Asha", "score": 50, "matched_skills": ["Python"],
                   "missing_skills": ["Docker"], "reasoning": "1 of 2"})
FORM = {"job_description": "Python, Docker", "resume_text": "Asha. Python developer, 2 years."}


def reply(text):
    return NS(text=text, usage_metadata=NS(prompt_token_count=10, candidates_token_count=5,
                                           total_token_count=15))


@pytest.fixture
def llm(monkeypatch):
    client = MagicMock()
    client.models.generate_content.return_value = reply(GOOD)
    monkeypatch.setattr(main, "get_client", lambda: client)
    monkeypatch.setattr(main, "RETRY_DELAY", 0)
    return client.models.generate_content


def pdf(text="Asha. Python developer, 2 years."):
    doc = fitz.open()
    page = doc.new_page()
    if text:
        page.insert_text((50, 50), text)
    return doc.tobytes()


def upload(data, kind="application/pdf"):
    return api.post("/analyze", data={"job_description": "Python"},
                    files={"resume_file": ("r.pdf", data, kind)})


def test_health():
    assert api.get("/health").status_code == 200


def test_success(llm):
    r = api.post("/analyze", data=FORM)
    assert r.status_code == 200 and r.json()["score"] == 50 and r.headers["X-Request-ID"]
    assert upload(pdf()).status_code == 200


def test_invalid_json_then_success(llm):
    llm.side_effect = [reply("oops"), reply(GOOD)]
    r = api.post("/analyze", data=FORM)
    assert r.status_code == 200 and llm.call_count == 2
    assert r.json()["token_usage"]["total_tokens"] == 30


@pytest.mark.parametrize("data,kind,status", [
    (b"", "application/pdf", 400), (b"hi", "text/plain", 415), (b"hi", "application/pdf", 400),
    (b"%PDF-broken", "application/pdf", 400), (b"x" * (5 * 1024 * 1024 + 1), "application/pdf", 413),
    (pdf(""), "application/pdf", 422)])
def test_bad_files(llm, data, kind, status):
    assert upload(data, kind).status_code == status


@pytest.mark.parametrize("error,status,calls", [
    (httpx.ReadTimeout("t"), 503, 3), (httpx.ConnectError("c"), 503, 3),
    (errors.APIError(429, {}), 503, 3), (errors.APIError(500, {}), 503, 3),
    (errors.APIError(401, {}), 502, 1)])
def test_llm_errors(llm, error, status, calls):
    llm.side_effect = error
    assert api.post("/analyze", data=FORM).status_code == status
    assert llm.call_count == calls


def test_always_invalid_json(llm):
    llm.return_value = reply("oops")
    assert api.post("/analyze", data=FORM).status_code == 502


@pytest.mark.parametrize("change,status", [
    ({"job_description": "  "}, 400), ({"resume_text": ""}, 400),
    ({"resume_text": "short"}, 422), ({"resume_text": "a" * 30000}, 413)])
def test_bad_input(llm, change, status):
    assert api.post("/analyze", data={**FORM, **change}).status_code == status


def test_missing_key(monkeypatch):
    monkeypatch.setattr(main, "_client", None)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert api.post("/analyze", data=FORM).status_code == 503
