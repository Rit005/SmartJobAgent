from __future__ import annotations

import logging
from pathlib import Path


def setup_logging() -> None:
    Path("logs").mkdir(parents=True, exist_ok=True)
    logfile = Path("logs") / "smartjobagent.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[logging.FileHandler(logfile), logging.StreamHandler()],
    )

