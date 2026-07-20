"""
Core ranking logic:
1. TF-IDF + cosine similarity between job description and resume text (semantic/keyword match)
2. Explicit skill-overlap scoring against a curated skills dictionary (interpretable match)
Final score blends both so results are both accurate and explainable to a reviewer.
"""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS_DB = [
    "python", "java", "javascript", "typescript", "c++", "c#", "react", "react.js",
    "next.js", "node.js", "express", "django", "flask", "fastapi", "spring boot",
    "html", "css", "tailwind css", "bootstrap", "sql", "mysql", "postgresql", "mongodb",
    "redis", "firebase", "aws", "azure", "gcp", "docker", "kubernetes", "git", "github",
    "ci/cd", "rest api", "graphql", "machine learning", "deep learning", "nlp",
    "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy", "data analysis",
    "data structures", "algorithms", "system design", "agile", "scrum", "jira",
    "figma", "ui/ux", "redux", "webpack", "linux", "bash", "microservices",
    "unit testing", "jest", "cypress", "selenium", "android", "kotlin", "swift",
    "flutter", "react native", "power bi", "tableau", "excel", "communication",
    "leadership", "problem solving", "team management",
]

def extract_skills(text):
    text_lower = text.lower()
    found = []
    for skill in SKILLS_DB:
        pattern = r"(?<![a-zA-Z0-9])" + re.escape(skill) + r"(?![a-zA-Z0-9])"
        if re.search(pattern, text_lower):
            found.append(skill)
    return found

def rank_candidates(job_description, candidates):
    """
    candidates: list of dicts with at least a 'text' key.
    Returns candidates with added 'similarity_score', 'skill_score', 'final_score',
    'matched_skills', 'missing_skills' (sorted by final_score desc).
    """
    jd_skills = set(extract_skills(job_description))

    corpus = [job_description] + [c["text"] for c in candidates]
    vectorizer = TfidfVectorizer(stop_words="english", max_df=0.95, min_df=1)
    tfidf_matrix = vectorizer.fit_transform(corpus)
    jd_vector = tfidf_matrix[0:1]
    resume_vectors = tfidf_matrix[1:]
    similarities = cosine_similarity(jd_vector, resume_vectors).flatten()

    for i, cand in enumerate(candidates):
        cand_skills = set(extract_skills(cand["text"]))
        matched = jd_skills & cand_skills
        skill_score = (len(matched) / len(jd_skills) * 100) if jd_skills else 50.0
        similarity_score = float(similarities[i]) * 100

        # Blend: 55% skill overlap (explainable, recruiter-trusted) + 45% TF-IDF similarity (context)
        final_score = round(0.55 * skill_score + 0.45 * similarity_score, 1)

        cand["similarity_score"] = round(similarity_score, 1)
        cand["skill_score"] = round(skill_score, 1)
        cand["final_score"] = min(final_score, 99.9)
        cand["matched_skills"] = sorted(matched)
        cand["missing_skills"] = sorted(jd_skills - matched)

    candidates.sort(key=lambda c: c["final_score"], reverse=True)
    for rank, cand in enumerate(candidates, start=1):
        cand["rank"] = rank

    return candidates
