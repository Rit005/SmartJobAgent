from __future__ import annotations

import re
from typing import List


def _extract_keywords(text: str) -> set[str]:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+ ]", " ", text)
    text = text.replace("+", "plus")
    tokens = {t for t in text.split() if len(t) >= 2}
    return tokens


def find_missing_skills(resume_skills: List[str], job_description: str) -> List[str]:
    """Compare resume tokens vs job description keywords."""
    resume_tokens = _extract_keywords(" ".join(resume_skills))
    job_tokens = _extract_keywords(job_description)

    missing = sorted([t for t in job_tokens if t not in resume_tokens])

    # Filter to likely skill-like tokens
    filtered: list[str] = []
    for t in missing:
        if any(k in t for k in [
            "python",
            "java",
            "javascript",
            "node",
            "react",
            "django",
            "flask",
            "sql",
            "aws",
            "gcp",
            "azure",
            "docker",
            "kubernetes",
            "redis",
            "spark",
            "pandas",
            "tensorflow",
            "pytorch",
            "excel",
            "git",
            "linux",
            "docker",
            "rest",
            "graphql",
            "ci",
            "cd",
        ]):
            filtered.append(t)

    # De-duplicate while preserving order
    dedup: list[str] = []
    seen = set()
    for x in filtered:
        if x not in seen:
            seen.add(x)
            dedup.append(x)

    return dedup[:8]

