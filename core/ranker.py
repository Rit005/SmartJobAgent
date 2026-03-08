from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


def _tokenize(s: str) -> set[str]:
    import re

    s = s.lower()
    s = re.sub(r"[^a-z0-9+ #]", " ", s)
    s = s.replace("+", "plus")
    return {t for t in s.split() if t}


def rank_jobs(
    jobs: list[dict[str, Any]],
    resume_skills: list[str],
    roles: list[str],
    analysis_technologies: list[str],
) -> list[dict[str, Any]]:
    """Compute match score for each job and sort descending."""

    resume_tokens = _tokenize(" ".join(resume_skills + analysis_technologies))
    role_tokens = _tokenize(" ".join(roles))

    ranked: list[dict[str, Any]] = []

    for job in jobs:
        title = job.get("job_title", "")
        desc = job.get("description", "")

        job_tokens = _tokenize(title + " " + desc)

        # Skill similarity
        skill_overlap = len(resume_tokens & job_tokens)
        skill_score = skill_overlap / max(1, len(resume_tokens))

        # Role similarity
        role_overlap = len(role_tokens & job_tokens)
        role_score = role_overlap / max(1, len(role_tokens))

        # Keyword overlap (simple heuristic)
        desc_tokens = _tokenize(desc)
        keyword_score = len(desc_tokens & resume_tokens) / max(1, len(resume_tokens))

        # Weighted sum
        match = round(100 * (0.55 * skill_score + 0.30 * role_score + 0.15 * keyword_score))
        match = max(0, min(100, match))

        job_copy = dict(job)
        job_copy["match_score"] = match
        ranked.append(job_copy)

    ranked.sort(key=lambda j: j.get("match_score", 0), reverse=True)
    logger.info("Ranked %d jobs", len(ranked))
    return ranked

