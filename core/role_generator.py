from __future__ import annotations

from typing import Any


def generate_roles(
    resume_text: str,
    analysis: dict[str, Any],
    career_interests: str,
) -> list[str]:
    """Generate 5–10 roles. Deterministic heuristics to avoid extra API calls."""

    skills = [s.lower() for s in analysis.get("skills", [])]
    techs = [t.lower() for t in analysis.get("technologies", [])]

    joined = " ".join(skills + techs)

    roles: list[str] = []

    def add(role: str) -> None:
        if role not in roles:
            roles.append(role)

    # Very lightweight mapping
    if any(k in joined for k in ["python", "django", "flask"]):
        add("Backend Developer")
        add("Software Engineer")

    if any(k in joined for k in ["java", "spring"]):
        add("Backend Developer")
        add("Java Developer")

    if any(k in joined for k in ["javascript", "node", "react", "angular", "vue"]):
        add("Full Stack Developer")
        add("Node.js Developer")
        add("Frontend Developer")

    if any(k in joined for k in ["aws", "gcp", "azure", "cloud"]):
        add("Cloud Engineer")

    if any(k in joined for k in ["devops", "docker", "kubernetes"]):
        add("DevOps Engineer")

    if any(k in joined for k in ["data", "sql", "pandas", "spark", "ml", "machine learning"]):
        add("Data Analyst")
        add("Machine Learning Engineer")

    if any(k in joined for k in ["security", "cyber"]):
        add("Security Analyst")

    # Use Gemini-derived roles if present
    for r in analysis.get("suggested_roles_from_resume", []) or []:
        if isinstance(r, str) and r.strip():
            add(r.strip())

    # Add interests-driven roles
    interests = (career_interests or "").lower()
    if "frontend" in interests:
        add("Frontend Developer")
    if "backend" in interests:
        add("Backend Developer")
    if "full stack" in interests:
        add("Full Stack Developer")
    if "devops" in interests:
        add("DevOps Engineer")
    if "data" in interests:
        add("Data Analyst")

    return roles[:10] if roles else ["Software Engineer"]

