"""ResumeIQ Pro - AI-Powered Career Intelligence Platform (Flask backend)."""

import io
import logging
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, send_file

load_dotenv()

from modules import gemini_client, matcher  # noqa: E402
from modules.docx_builder import build_resume_docx  # noqa: E402
from modules.extractor import ExtractionError, extract_text  # noqa: E402
from modules.pipeline import analyze_resume  # noqa: E402
from modules.roles import ROLES  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("resumeiq")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB uploads
app.config["JSON_SORT_KEYS"] = False

SAMPLE_PATH = os.path.join(os.path.dirname(__file__), "sample", "sample_resume.txt")


def _err(message: str, status: int = 400):
    return jsonify({"ok": False, "error": message}), status


@app.get("/")
def index():
    return render_template("index.html", roles=list(ROLES), ai_enabled=gemini_client.is_available())


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/api/config")
def config():
    return jsonify({
        "roles": list(ROLES),
        "gemini": gemini_client.is_available(),
        "semantic": matcher.semantic_available() if os.getenv("PRELOAD_SBERT") else None,
    })


@app.get("/api/sample")
def sample():
    with open(SAMPLE_PATH, encoding="utf-8") as fh:
        return jsonify({"ok": True, "text": fh.read()})


@app.post("/api/analyze")
def analyze():
    target_role = (request.form.get("target_role") or "").strip()
    job_description = (request.form.get("job_description") or "")[:8000]
    upload = request.files.get("resume")

    try:
        if upload and upload.filename:
            text = extract_text(upload.filename, upload.read())
        else:
            text = (request.form.get("resume_text") or "").strip()
            if len(text) < 80:
                return _err("Please upload a resume file or paste at least a few lines of resume text.")
            text = text[:30000]
        result = analyze_resume(text, target_role, job_description)
    except ExtractionError as exc:
        return _err(str(exc))
    except Exception:
        log.exception("Analysis failed")
        return _err("Something went wrong while analysing the resume.", 500)

    result["ai_available"] = gemini_client.is_available()
    return jsonify(result)


@app.post("/api/improve")
def improve():
    """Gemini-powered feedback. Falls back to the rule-based suggestions already in the analysis."""
    analysis = request.get_json(silent=True) or {}
    if not analysis.get("resume_text") or "skills" not in analysis or "ats" not in analysis:
        return _err("Missing analysis data.")
    if not gemini_client.is_available():
        return jsonify({"ok": True, "source": "rules", "suggestions": analysis.get("suggestions", []),
                        "summary": "", "note": "Set GEMINI_API_KEY to enable Gemini suggestions."})
    try:
        out = gemini_client.improve(analysis)
        return jsonify({"ok": True, "source": "gemini", **out})
    except Exception:
        log.exception("Gemini request failed")
        return jsonify({"ok": True, "source": "rules", "suggestions": analysis.get("suggestions", []),
                        "summary": "", "note": "Gemini is unavailable right now; showing rule-based tips."})


@app.post("/api/download")
def download():
    analysis = request.get_json(silent=True) or {}
    if "parsed" not in analysis or "skills" not in analysis:
        return _err("Missing analysis data.")
    summary = str(analysis.get("ai_summary", ""))[:1200]
    data = build_resume_docx(analysis, summary)
    return send_file(
        io.BytesIO(data), as_attachment=True, download_name="Optimized_Resume.docx",
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )


@app.errorhandler(413)
def too_large(_e):
    return _err("File is too large. Maximum size is 5 MB.", 413)


@app.errorhandler(404)
def not_found(_e):
    return _err("Not found.", 404)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=os.getenv("FLASK_DEBUG", "0") == "1")
