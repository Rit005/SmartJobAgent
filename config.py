from __future__ import annotations

import os
from dataclasses import dataclass


def _get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if value is None or value == "":
        raise RuntimeError(
            f"Missing required environment variable: {name}. "
            "Set it in .env or export it in your shell."
        )
    return value


@dataclass(frozen=True)
class Settings:
    # Gemini
    GEMINI_API_KEY: str
    GEMINI_MODEL: str

    # Scraping
    USER_AGENT: str
    MAX_JOBS_PER_SOURCE: int
    TIMEOUT_MS: int

    # Ranking
    TOP_K: int


def load_settings() -> Settings:
    return Settings(
        GEMINI_API_KEY=_get_env("GEMINI_API_KEY"),
        GEMINI_MODEL=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        USER_AGENT=os.getenv(
            "USER_AGENT",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
        ),
        MAX_JOBS_PER_SOURCE=int(os.getenv("MAX_JOBS_PER_SOURCE", "30")),
        TIMEOUT_MS=int(os.getenv("TIMEOUT_MS", "30000")),
        TOP_K=int(os.getenv("TOP_K", "10")),
    )

