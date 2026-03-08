from __future__ import annotations

import logging
from typing import Any

import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


def scrape_unstop(role: str, preferred_location: str, remote_only: bool) -> list[dict[str, Any]]:
    logger.info("[Unstop] role=%s location=%s remote_only=%s", role, preferred_location, remote_only)
    try:
        # Best-effort placeholder URL
        url = f"https://unstop.com/jobs/"  # job search requires parameters
        resp = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        _ = resp.status_code
        soup = BeautifulSoup(resp.text, "lxml")
        _ = soup.title.text if soup.title else ""
    except Exception:
        logger.exception("Unstop scraping failed")
        return []

    return []

