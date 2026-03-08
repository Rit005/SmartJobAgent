from __future__ import annotations

import json
import logging
from typing import Any

import google.generativeai as genai

logger = logging.getLogger(__name__)


def analyze_resume_with_gemini(
    resume_text: str,
    career_interests: str,
    model: str,
    api_key: str,
) -> dict[str, Any]:
    """Analyze resume using Gemini and return structured JSON."""
    genai.configure(api_key=api_key)
    m = genai.GenerativeModel(model)

    prompt = f"""
You are an expert career assistant.
Analyze the candidate's resume to extract structured information.

Return ONLY valid JSON with this schema:
{{
  "skills": string[],
  "technologies": string[],
  "experience_level": "fresher"|"junior"|"mid"|"senior"|"unknown",
  "suggested_roles_from_resume": string[]
}}

Rules:
- skills: include hard skills + relevant tools/languages found in the resume.
- technologies: include frameworks, databases, cloud, and platforms.
- suggested_roles_from_resume: derive 5-10 job titles that match the resume.
- Use career interests as additional context.

CANDIDATE CAREER INTERESTS:
{career_interests}

RESUME TEXT:
{resume_text}
"""

    try:
        logger.info("Gemini analyze resume request started")
        resp = m.generate_content(prompt)
        text = getattr(resp, "text", None) or str(resp)
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()
        data = json.loads(text)
        logger.info("Gemini analyze resume request succeeded")
        return data
    except json.JSONDecodeError:
        logger.exception("Gemini returned non-JSON output")
        raise
    except Exception:
        logger.exception("Gemini analysis failed")
        raise
