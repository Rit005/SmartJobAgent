from __future__ import annotations

import logging
import re
from pathlib import Path

import pdfplumber
from docx import Document

logger = logging.getLogger(__name__)


def _clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def parse_resume(resume_path: Path) -> str:
    """Extract and clean full text from a PDF or DOCX resume."""
    logger.info("Parsing resume: %s", resume_path)
    if resume_path.suffix.lower() == ".pdf":
        return _parse_pdf(resume_path)
    if resume_path.suffix.lower() == ".docx":
        return _parse_docx(resume_path)

    raise ValueError("Unsupported resume format. Please provide a PDF or DOCX.")


def _parse_pdf(path: Path) -> str:
    try:
        parts: list[str] = []
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                txt = page.extract_text() or ""
                parts.append(txt)
        return _clean_text("\n".join(parts))
    except Exception:
        logger.exception("Failed to parse PDF")
        raise


def _parse_docx(path: Path) -> str:
    try:
        doc = Document(path)
        parts = [p.text for p in doc.paragraphs if p.text and p.text.strip()]
        return _clean_text("\n".join(parts))
    except Exception:
        logger.exception("Failed to parse DOCX")
        raise

