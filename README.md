# SmartJobAgent

Automatically finds relevant jobs for a user using AI (Gemini) and web scraping.

## Features
- Parse resume from **PDF** and **DOCX**
- Gemini analysis to extract skills, experience level, technologies, and suggested roles
- Generate 5–10 roles tailored to the resume + user interests
- Scrape multiple job sources
- Rank jobs by relevance
- Skill gap analysis (missing skills)
- Export results to timestamped Excel
- Logging

## Tech
Python 3.11+
- Playwright, BeautifulSoup4, requests
- pandas, openpyxl
- pdfplumber, python-docx
- google-generativeai
- python-dotenv, logging

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install

# Configure environment
cp .env.example .env 2>/dev/null || true
# Edit .env and set GEMINI_API_KEY
```

## Run
```bash
source .venv/bin/activate
python main.py
```

## Output
- Excel files are saved to: `output/`
- Logs are saved to: `logs/`

