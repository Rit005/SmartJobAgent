from __future__ import annotations

import logging
from typing import Any

from scrapers.jobspy_scraper import scrape_jobspy
from scrapers.instahyre_scraper import scrape_instahyre
from scrapers.unstop_scraper import scrape_unstop
from scrapers.internshala_scraper import scrape_internshala

logger = logging.getLogger(__name__)


def _dedupe(jobs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    out: list[dict[str, Any]] = []
    for j in jobs:
        key = f"{j.get('job_title','').lower()}|{j.get('company','').lower()}|{j.get('apply_link','')}|{j.get('source','')}"
        if key in seen:
            continue
        seen.add(key)
        out.append(j)
    return out


def scrape_all(
    roles: list[str],
    preferred_location: str,
    remote_only: bool,
) -> list[dict[str, Any]]:
    jobs: list[dict[str, Any]] = []

    for role in roles:

        role_jobs = scrape_jobspy(
            role=role,
            preferred_location=preferred_location,
            remote_only=remote_only,
        )

        print(f"{role}: {len(role_jobs)} jobs")

    jobs.extend(role_jobs)
    print(f"{role}: {len(role_jobs)} jobs")

    jobs.extend(role_jobs)

    merged = _dedupe(jobs)
    logger.info("Scraped total jobs (deduped): %d", len(merged))
    return merged

