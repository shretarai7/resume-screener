# Smart Resume Screener & Candidate Ranking Tool

A working AI/ML tool that ranks resumes against a job description — upload a JD and a
batch of resumes (PDF, DOCX, or TXT), and it scores + ranks every candidate with an
explainable breakdown of matched and missing skills.

## How the ranking works
Each resume gets a **final score out of 100**, blended from two signals:

1. **Skill overlap (55% weight)** — resume text is scanned against a curated list of
   ~70 tech/soft skills (React, Node.js, SQL, Docker, communication, etc.) and compared
   to skills detected in the job description. This is the interpretable part a recruiter
   can trust: "8 of 10 required skills found."
2. **TF-IDF + cosine similarity (45% weight)** — the full resume text and job description
   are vectorized with TF-IDF and compared for overall contextual similarity, catching
   relevant experience that isn't just keyword-matching.

This blend avoids the two common failure modes of resume screening tools: pure keyword
matching (easy to game, misses context) and pure semantic similarity (hard to explain
to a recruiter why someone ranked where they did).

## Project structure
```
resume-screener/
├── app.py                 # Flask backend + /api/rank endpoint
├── resume_parser.py        # extracts text + name/email/phone from PDF/DOCX/TXT
├── ranker.py               # TF-IDF similarity + skill-matching scoring engine
├── templates/index.html    # UI page
├── static/style.css        # design system (paper/ink/highlighter theme)
├── static/script.js        # drag-drop upload, API calls, result rendering
├── sample_resumes/         # 4 sample resumes to test with immediately
├── uploads/                # temp storage during processing (auto-cleaned)
└── requirements.txt
```

## Run it locally
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000, paste a job description, and drag in the sample resumes
from `sample_resumes/` (or your own PDFs) to see it rank them live.

## Tested and working
Ran end-to-end against `sample_resumes/` with a frontend developer JD requiring React,
TypeScript, Tailwind CSS, REST API, and Git:
- Full-stack candidate (matching skillset) ranked #1 at 72.1
- Frontend candidate (partial match) ranked #2 at 54.1
- Backend-only and unrelated candidates ranked lowest (12.0 and 7.6)

## For interviews / portfolio
- Explain the **weighted blend** (skill overlap + TF-IDF similarity) — this is the part
  interviewers usually probe, since it shows you thought about explainability vs. pure
  ML black-box scoring.
- To extend: add spaCy NER for smarter name/entity extraction, weight skills by how
  many times they appear or where (e.g. "Skills" section vs buried in a project),
  or add a resume "red flag" detector (employment gaps, keyword stuffing).
- The skill dictionary in `ranker.py` (`SKILLS_DB`) is easy to extend for other domains
  (e.g. add "SEO", "Google Ads" for a marketing-role version of this same tool).

## Tech stack
Python, Flask, scikit-learn (TF-IDF, cosine similarity), pdfplumber, python-docx,
vanilla JS + CSS (no framework needed for this scale)
