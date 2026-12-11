<div align="center">

# 📄 Smart Resume Screener

### Rank resumes against any job description, with a score you can actually explain.

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Open_App-black?style=for-the-badge)](https://resume-screener-lilac-five.vercel.app)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Vercel](https://img.shields.io/badge/Deployed_on-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://resume-screener-lilac-five.vercel.app)

**[🌐 Try the live demo](https://resume-screener-lilac-five.vercel.app)** · **[🐞 Report a bug](../../issues)** · **[💡 Request a feature](../../issues)**

</div>

---

## ✨ What it does

Paste a job description, drop in a batch of resumes (**PDF, DOCX or TXT**), and get every candidate **scored out of 100 and ranked**, with a clear breakdown of which skills matched and which are missing.

| | Feature |
|---|---|
| 📥 | Drag-and-drop upload for multiple resumes at once |
| 🎯 | Final score out of 100 for every candidate |
| 🔍 | Matched vs. missing skills shown for each resume |
| 👤 | Auto-extracts name, email and phone from the resume |
| ⚡ | Results appear in seconds, no sign-up needed |

---

## 🧠 How the ranking works

Each resume gets a **final score out of 100**, blended from two signals:

```mermaid
flowchart LR
    JD[📝 Job Description] --> S[Skill Overlap<br/>55%]
    R[📄 Resume] --> S
    JD --> T[TF-IDF + Cosine Similarity<br/>45%]
    R --> T
    S --> F((🏆 Final Score<br/>/ 100))
    T --> F
```

**1. Skill overlap (55%)**: The resume is scanned against a curated list of ~70 tech and soft skills (React, Node.js, SQL, Docker, communication, etc.) and compared with the skills found in the job description. This is the interpretable part a recruiter can trust: *"8 of 10 required skills found."*

**2. TF-IDF + cosine similarity (45%)**: The full resume and job description are vectorized with TF-IDF and compared for overall similarity. This catches relevant experience that isn't just keyword matching.

> 💡 **Why blend them?** It avoids two common failure modes: pure keyword matching (easy to game, misses context) and pure semantic similarity (hard to explain why someone ranked where they did).

---

## 🧪 Tested example

Run against the files in `sample_resumes/` with a frontend developer JD requiring **React, TypeScript, Tailwind CSS, REST API and Git**:

| Rank | Candidate profile | Score |
|:---:|---|:---:|
| 🥇 1 | Full-stack (matching skillset) | **72.1** |
| 🥈 2 | Frontend (partial match) | **54.1** |
| 3 | Backend-only | **12.0** |
| 4 | Unrelated | **7.6** |

---

## 🛠️ Tech stack

| Layer | Tools |
|---|---|
| **Backend** | Python, Flask |
| **ML / NLP** | scikit-learn (TF-IDF, cosine similarity) |
| **File parsing** | pdfplumber, python-docx |
| **Frontend** | Vanilla JavaScript, HTML, CSS |
| **Hosting** | Vercel |

---

## 📁 Project structure

```
resume-screener/
├── app.py                  # Flask backend + /api/rank endpoint
├── resume_parser.py        # extracts text + name/email/phone from PDF/DOCX/TXT
├── ranker.py               # TF-IDF similarity + skill-matching scoring engine
├── templates/index.html    # UI page
├── static/style.css        # design system (paper/ink/highlighter theme)
├── static/script.js        # drag-drop upload, API calls, result rendering
├── sample_resumes/         # 4 sample resumes to test with immediately
├── uploads/                # temp storage during processing (auto-cleaned)
└── requirements.txt
```

---

## 🚀 Run it locally

```bash
# 1. Clone
git clone https://github.com/shretarai7/resume-screener.git
cd resume-screener

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the app
python app.py
```

Open **http://127.0.0.1:5000**, paste a job description and drag in the files from `sample_resumes/` (or your own PDFs) to see the ranking live.

> ⚠️ **Note:** the hosted demo runs on Vercel, which limits uploads to about 4.5 MB per request. Upload a few resumes at a time.

---

## 🔭 Ideas for extending it

<details>
<summary><b>Click to expand</b></summary>

- 🏷️ Add **spaCy NER** for smarter name and entity extraction
- ⚖️ Weight skills by how often they appear, or where (e.g. a "Skills" section vs. buried in a project)
- 🚩 Add a **red-flag detector** (employment gaps, keyword stuffing)
- 🌍 Extend `SKILLS_DB` in `ranker.py` for other domains (e.g. "SEO", "Google Ads" for a marketing version)

</details>

---

<div align="center">

Made with ❤️ by [Shreta Rai](https://github.com/shretarai7)

⭐ If you found this useful, consider starring the repo!

</div>
