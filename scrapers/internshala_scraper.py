from __future__ import annotations

import logging
from typing import Any

import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


def scrape_internshala(role: str, preferred_location: str, remote_only: bool) -> list[dict[str, Any]]:
    logger.info("[Internshala] role=%s location=%s remote_only=%s", role, preferred_location, remote_only)
    try:
        # Skeleton: Internshala uses complex search parameters; keep runnable.
        url = "https://internshala.com/internships/"
        resp = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        _ = resp.status_code
        soup = BeautifulSoup(resp.text, "lxml")
        _ = soup.title.text if soup.title else ""
    except Exception:
        logger.exception("Internshala scraping failed")
        return []

    return []

