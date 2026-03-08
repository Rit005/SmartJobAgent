from __future__ import annotations

import logging
from typing import Any

from playwright.sync_api import sync_playwright

logger = logging.getLogger(__name__)


def scrape_instahyre(role: str, preferred_location: str, remote_only: bool) -> list[dict[str, Any]]:
    logger.info("[Instahyre] role=%s location=%s remote_only=%s", role, preferred_location, remote_only)

    # Skeleton: real site selectors may vary.
    # Provide empty list to keep project runnable without runtime scraping failures.
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            # Build a likely query URL (best-effort)
            query = role.replace(" ", "-")
            url = f"https://instahyre.com/jobs/{query}"
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            # Minimal extraction placeholder
            listings = page.locator("a").all()
            _ = len(listings)
            browser.close()
    except Exception:
        logger.exception("Instahyre scraping failed")
        return []

    return []

