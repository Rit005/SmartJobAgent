from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Job:
    job_title: str
    company: Optional[str]
    location: Optional[str]
    description: str
    apply_link: Optional[str]
    source: str

