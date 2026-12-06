# ResumeIQ Pro: AI-Powered Career Intelligence Platform

Upload a resume (PDF / DOCX / TXT) and get an ATS-style score, role matching, skill-gap analysis,
Gemini-powered feedback, a personalized learning roadmap and a downloadable optimized resume.

**Stack:** Python · Flask · HTML/CSS/JavaScript · Google Gemini API · Scikit-learn (TF-IDF, cosine similarity) ·
Sentence Transformers (optional) · PDFPlumber · Python-docx · Pandas · Python-dotenv

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                   # add your GEMINI_API_KEY
python app.py                                          # http://localhost:5000
```

Get a free Gemini key at https://aistudio.google.com/apikey. Without a key the app still works and
shows rule-based suggestions instead of Gemini feedback.

Optional semantic matching (SBERT, large PyTorch download): `pip install -r requirements-optional.txt`.
If it is not installed, the app falls back to TF-IDF automatically.

Run tests: `python -m unittest discover -s tests`

## How it works

| Stage | Concept | Module |
|---|---|---|
| Text extraction | PDFPlumber / python-docx | `modules/extractor.py` |
| Resume understanding | NLP: sections, contact info, skill taxonomy, action verbs, metrics | `modules/nlp.py`, `skills_db.py` |
| Keyword importance | TF-IDF top terms | `modules/nlp.py` |
| Role / JD matching | TF-IDF + cosine similarity | `modules/matcher.py` |
| Contextual matching | Sentence-Transformers embeddings (optional) | `modules/matcher.py` |
| Skill gap analysis | Required vs detected skills per role | `modules/pipeline.py` |
| ATS-style score | Heuristic, 0-100 (below) | `modules/pipeline.py` |
| Generative feedback | Gemini API (JSON output) | `modules/gemini_client.py` |
| Roadmap | Missing skills mapped to 2-week learning steps | `modules/roles.py` |

**ATS score (heuristic, not a real ATS):** skill match 40 · keyword relevance (TF-IDF cosine, plus SBERT when
available) 20 · structure/sections 15 · impact (metrics + action verbs) 15 · length/formatting 10.
Cosine values are calibrated onto a 0-1 scale (`calibrate_*` in `matcher.py`); tune these to taste.

## Deploy

**Render (free tier):** push to GitHub → New Web Service → it reads `render.yaml`. Add `GEMINI_API_KEY`
in the dashboard. Health check path: `/health`.

**Docker:** `docker build -t resumeiq . && docker run -p 5000:5000 -e GEMINI_API_KEY=... resumeiq`

**Heroku / Railway:** uses the `Procfile` (gunicorn).

## API

| Endpoint | Purpose |
|---|---|
| `POST /api/analyze` | multipart: `resume` file or `resume_text`; optional `target_role`, `job_description` |
| `POST /api/improve` | JSON analysis in → Gemini suggestions + summary out |
| `POST /api/download` | JSON analysis in → optimized `.docx` out |
| `GET /api/sample`, `/health` | sample resume, health check |

## Notes

- Resumes are processed in memory and never stored on the server; history lives in your browser (localStorage).
- The optimized resume only contains content from your own resume. Missing skills are never added as claimed skills.
- Extend roles/skills in `modules/roles.py` and `modules/skills_db.py`.

## Resume description

**ResumeIQ Pro: AI-Powered Career Intelligence Platform.** Built a full-stack platform that scores resumes against
target roles using NLP, TF-IDF, cosine similarity and Sentence-Transformer embeddings, identifies skill gaps,
generates personalized learning roadmaps, and produces Gemini-powered resume feedback.
*Technologies: Python, Flask, HTML, CSS, JavaScript, Google Gemini API, NLP, Scikit-learn, TF-IDF, Cosine Similarity,
Sentence Transformers, PDFPlumber, Python-docx.*
