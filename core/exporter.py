from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

logger = logging.getLogger(__name__)


def export_to_excel(ranked_jobs: list[dict[str, Any]]) -> str:
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = output_dir / f"jobs_{ts}.xlsx"

    rows: list[dict[str, Any]] = []
    for j in ranked_jobs:
        rows.append(
            {
                "Job Title": j.get("job_title"),
                "Company": j.get("company"),
                "Location": j.get("location"),
                "Match Score": j.get("match_score"),
                "Missing Skills": ", ".join(j.get("missing_skills", []) or []),
                "Apply Link": j.get("apply_link"),
                "Source": j.get("source"),
            }
        )

    df = pd.DataFrame(rows)
    df.to_excel(out_path, index=False, engine="openpyxl")
    logger.info("Exported %d jobs to %s", len(rows), out_path)
    return str(out_path)

