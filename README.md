# resume-analyzer-ai
# ResumeIQ Pro: AI-Powered Career Intelligence Platform

Upload a resume (PDF / DOCX / TXT) and get an ATS-style score, role matching, skill-gap analysis,
Gemini-powered feedback, a personalized learning roadmap and a downloadable optimized resume.



## Features

- ATS-style resume score (0-100) with a transparent breakdown
- Role match across 11 job roles (AI Engineer, ML Engineer, Data Scientist, and more)
- Skill-gap analysis with a radar chart and missing-skills list
- Gemini-powered improvement suggestions and professional summary
- Personalized learning roadmap based on missing skills
- Optional job description matching
- Optimized resume download (.docx)
- Analysis history saved in your browser

## Tech stack

| Technology | Purpose |
|---|---|
| Python | Backend logic and AI processing |
| Flask | Backend framework: requests, uploads, analysis |
| HTML, CSS, JavaScript | Frontend UI, styling, interactions |
| Google Gemini API | Generative AI resume feedback |
| Scikit-learn | TF-IDF and cosine similarity |
| Sentence Transformers | Optional semantic matching |
| PDFPlumber | Extract text from PDF resumes |
| Python-docx | Read and generate DOCX files |
| Pandas, Python-dotenv | Data processing, environment variables |

## AI / ML concepts

1. **NLP:** extract sections, contact info, skills, action verbs and metrics
2. **TF-IDF:** identify important words and skills
3. **Cosine similarity:** compare resume content with job requirements
4. **Semantic matching:** contextual similarity using Sentence Transformers (optional)
5. **Generative AI:** Gemini suggests resume improvements
6. **Skill gap analysis:** find missing skills for a target role
7. **ATS-style scoring:** heuristic score from matching criteria

## Architecture

```
Frontend (HTML + CSS + JS)
        |
Backend (Python + Flask)
        |
AI / ML (NLP + TF-IDF + Cosine Similarity [+ SBERT])
        |
Generative AI (Google Gemini API)
        |
Output: ATS score + Skill gaps + Feedback + Roadmap
```

## ATS score (heuristic)

This is a guidance score, not a real ATS result.

| Component | Weight |
|---|---|
| Skill match | 40 |
| Keyword relevance (TF-IDF cosine, plus SBERT if available) | 20 |
| Resume structure | 15 |
| Impact (metrics + action verbs) | 15 |
| Length and formatting | 10 |

## Run locally

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then add your GEMINI_API_KEY
python app.py                    # http://localhost:5000
```

Environment variables (`.env`):

```
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-3.8-flash
USE_SBERT=auto
```

Get a key at https://aistudio.google.com/apikey. Without a key the app still works and shows
rule-based suggestions.

Optional semantic matching (large download): `pip install -r requirements-optional.txt`.
If not installed, the app falls back to TF-IDF automatically.

Run tests: `python -m unittest discover -s tests`

## Deploy on Render

1. Push this repo to GitHub.
2. Render: New, Web Service, select the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app --workers 2 --timeout 120 --bind 0.0.0.0:$PORT`
5. Add environment variables: `GEMINI_API_KEY`, `GEMINI_MODEL`, `USE_SBERT=0`
6. Health check path: `/health`

Docker: `docker build -t resumeiq . && docker run -p 5000:5000 -e GEMINI_API_KEY=... resumeiq`

## API

| Endpoint | Purpose |
|---|---|
| `POST /api/analyze` | `resume` file or `resume_text`; optional `target_role`, `job_description` |
| `POST /api/improve` | Analysis JSON in, Gemini suggestions out |
| `POST /api/download` | Analysis JSON in, optimized `.docx` out |
| `GET /api/sample` | Sample resume |
| `GET /health` | Health check |

## Project structure

```
app.py                  Flask app and routes
modules/
  extractor.py          PDF / DOCX / TXT text extraction
  nlp.py                Parsing, skill extraction, keywords
  matcher.py            TF-IDF, cosine similarity, SBERT
  pipeline.py           Scoring, skill gap, roadmap
  gemini_client.py      Gemini API wrapper
  docx_builder.py       Optimized resume generator
  roles.py, skills_db.py  Role definitions and skill taxonomy
templates/, static/     Dashboard UI
tests/                  Smoke tests
```
<img width="926" height="475" alt="image" src="https://github.com/user-attachments/assets/8fb12a7e-ddf8-4968-97c8-b77d7640db1b" />

## Privacy and limitations

- Resumes are processed in memory and not stored on the server. History is kept in your browser only.
- The optimized resume uses only content from your own resume. Missing skills are never added as claimed skills.
- Scores are heuristic and depend on the skill taxonomy and weights in `modules/`.
