"""
Handles reading resumes in PDF, DOCX, or TXT format and pulling out
basic contact info (name guess, email, phone) plus raw text for scoring.
"""
import re
import os

def extract_text(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".pdf":
        return _extract_pdf(filepath)
    elif ext == ".docx":
        return _extract_docx(filepath)
    elif ext == ".txt":
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    else:
        raise ValueError(f"Unsupported file type: {ext}")

def _extract_pdf(filepath):
    import pdfplumber
    text = []
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
    return "\n".join(text)

def _extract_docx(filepath):
    import docx
    doc = docx.Document(filepath)
    return "\n".join(p.text for p in doc.paragraphs)

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(\+?\d{1,3}[-.\s]?)?(\d{10}|\d{3}[-.\s]\d{3}[-.\s]\d{4})")

def extract_contact_info(text, fallback_name):
    email_match = EMAIL_RE.search(text)
    phone_match = PHONE_RE.search(text)

    # Guess name: first non-empty line that isn't an email/phone/url and is short-ish
    name = fallback_name
    for line in text.splitlines()[:8]:
        line = line.strip()
        if not line:
            continue
        if EMAIL_RE.search(line) or PHONE_RE.search(line) or "http" in line.lower():
            continue
        if 2 <= len(line.split()) <= 5 and len(line) < 50 and not any(ch.isdigit() for ch in line):
            name = line
            break

    return {
        "name": name,
        "email": email_match.group(0) if email_match else "Not found",
        "phone": phone_match.group(0) if phone_match else "Not found",
    }
