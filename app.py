import os
import uuid
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

from resume_parser import extract_text, extract_contact_info
from ranker import rank_candidates

app = Flask(__name__)
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)
ALLOWED_EXT = {".pdf", ".docx", ".txt"}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/rank", methods=["POST"])
def api_rank():
    job_description = request.form.get("job_description", "").strip()
    files = request.files.getlist("resumes")

    if not job_description:
        return jsonify({"error": "Job description is required."}), 400
    if not files:
        return jsonify({"error": "Please upload at least one resume."}), 400

    candidates = []
    errors = []

    for f in files:
        if f.filename == "":
            continue
        ext = os.path.splitext(f.filename)[1].lower()
        if ext not in ALLOWED_EXT:
            errors.append(f"{f.filename}: unsupported file type")
            continue

        safe_name = f"{uuid.uuid4().hex}{ext}"
        save_path = os.path.join(UPLOAD_DIR, safe_name)
        f.save(save_path)

        try:
            text = extract_text(save_path)
            if not text or not text.strip():
                errors.append(f"{f.filename}: no readable text found")
                continue
            fallback_name = os.path.splitext(f.filename)[0].replace("_", " ").replace("-", " ").title()
            contact = extract_contact_info(text, fallback_name)
            candidates.append({
                "filename": f.filename,
                "text": text,
                **contact,
            })
        except Exception as e:
            errors.append(f"{f.filename}: {str(e)}")
        finally:
            if os.path.exists(save_path):
                os.remove(save_path)

    if not candidates:
        return jsonify({"error": "No resumes could be read.", "details": errors}), 400

    ranked = rank_candidates(job_description, candidates)

    # strip raw text before sending to client (keep payload light)
    for c in ranked:
        c.pop("text", None)

    return jsonify({"candidates": ranked, "errors": errors})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
