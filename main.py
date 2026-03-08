from __future__ import annotations

import sys
from pathlib import Path

from dotenv import load_dotenv

from config import load_settings
from core.exporter import export_to_excel
from core.ai_client import analyze_resume_with_gemini
from core.role_generator import generate_roles
from core.ranker import rank_jobs
from core.skill_gap import find_missing_skills
from core.resume_parser import parse_resume
from scrapers.scraper_manager import scrape_all


def prompt_user() -> tuple[Path, str, str, bool]:
    resume_path = Path(input("Enter resume path: ").strip()).expanduser().resolve()
    career_interests = input("Enter career interests: ").strip()
    preferred_location = input("Preferred location: ").strip()
    remote_only_raw = input("Remote only? (Y/N): ").strip().lower()
    remote_only = remote_only_raw.startswith("y")
    return resume_path, career_interests, preferred_location, remote_only


def main() -> None:
    load_dotenv()
    settings = load_settings()

    try:
        resume_path, career_interests, preferred_location, remote_only = prompt_user()
        if not resume_path.exists():
            raise FileNotFoundError(f"Resume not found: {resume_path}")

        print("Resume loaded successfully.")

        print("Analyzing resume...")
        resume_text = parse_resume(resume_path)

        analysis = analyze_resume_with_gemini(
            resume_text=resume_text,
            career_interests=career_interests,
            model=settings.GEMINI_MODEL,
            api_key=settings.GEMINI_API_KEY,
        )

        print("Generating job roles...")
        roles = generate_roles(
            resume_text=resume_text,
            analysis=analysis,
            career_interests=career_interests,
        roles = generate_roles(...)
        ) 

        print("Searching jobs...")
        jobs = scrape_all(
            roles=roles,
            preferred_location=preferred_location,
            remote_only=remote_only,
        )

        ranked = rank_jobs(
            jobs=jobs,
            resume_skills=analysis.get("skills", []),
            roles=roles,
            analysis_technologies=analysis.get("technologies", []),
        )

        for job in ranked:
            job["missing_skills"] = find_missing_skills(
                resume_skills=analysis.get("skills", []),
                job_description=job.get("description", ""),
            )

        print("Ranking jobs...")

        if not ranked:
            print("Found 0 jobs.")
            return

        top_job = ranked[0]
        print(f"Found {len(ranked)} jobs.")
        print(f"Top Match: {top_job.get('job_title')} - {top_job.get('match_score')}%")

        print("Exporting results...")
        out_path = export_to_excel(ranked_jobs=ranked)
        print(f"Results saved to {out_path}")

    except KeyboardInterrupt:
        print("Interrupted.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

