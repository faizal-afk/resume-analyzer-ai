"""Lightweight NLP: resume parsing, skill extraction, impact analysis, keyword mining (TF-IDF)."""

import re
from functools import lru_cache

from .skills_db import SKILLS, IMPLIES

# ----------------------------------------------------------------------------
# Skill extraction
# ----------------------------------------------------------------------------


@lru_cache(maxsize=1)
def _compiled():
    compiled = {}
    for key, (_name, _short, aliases) in SKILLS.items():
        alts = "|".join(re.escape(a.lower()) for a in sorted(aliases, key=len, reverse=True))
        compiled[key] = re.compile(r"(?<![a-z0-9+#])(?:" + alts + r")(?![a-z0-9+#])")
    return compiled


def extract_skills(text: str) -> list:
    """Return skill keys found in the text (ordered by taxonomy order)."""
    low = text.lower()
    found = {key for key, rx in _compiled().items() if rx.search(low)}
    for key in list(found):  # conservative implications (TensorFlow -> Deep Learning ...)
        found.update(IMPLIES.get(key, []))
    return [k for k in SKILLS if k in found]


# ----------------------------------------------------------------------------
# Resume parsing
# ----------------------------------------------------------------------------

EMAIL_RX = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RX = re.compile(r"(?:\+?\d{1,3}[\s-]?)?\d{3,5}[\s-]?\d{3,5}(?:[\s-]?\d{2,5})?")
LINK_RX = re.compile(r"(?:https?://)?(?:www\.)?(?:linkedin\.com|github\.com)/[\w\-./]+", re.I)

SECTION_HEADINGS = {
    "summary": r"(professional\s+)?(summary|objective|profile|about(\s+me)?|career\s+objective)",
    "skills": r"(technical\s+|key\s+|core\s+)?skills(\s*&\s*tools|\s+and\s+tools)?|technologies|tech\s+stack|competencies",
    "projects": r"(academic\s+|personal\s+|key\s+)?projects?",
    "experience": r"(work\s+|professional\s+)?experience|internships?|employment(\s+history)?",
    "education": r"education(al)?(\s+background|\s+qualifications?)?|academics?",
    "certifications": r"certifications?|courses|licenses?",
    "achievements": r"achievements?|awards?|accomplishments?",
}
_HEADING_RX = {name: re.compile(rf"^\W*(?:{pat})\W*$", re.I) for name, pat in SECTION_HEADINGS.items()}

ACTION_VERBS = {
    "built", "developed", "designed", "implemented", "optimized", "optimised", "created", "led", "launched",
    "improved", "reduced", "increased", "automated", "deployed", "engineered", "architected", "trained",
    "analyzed", "analysed", "integrated", "delivered", "managed", "achieved", "streamlined", "migrated",
    "refactored", "established", "enhanced", "accelerated", "constructed", "produced", "generated",
}
WEAK_PHRASES = ("responsible for", "worked on", "helped", "involved in", "assisted", "participated in", "tasked with")
METRIC_RX = re.compile(
    r"(\b\d+(?:\.\d+)?\s?(?:%|x\b|k\b|m\b|\+)|\$\s?\d|₹\s?\d|\b\d+\s?(?:users|records|images|requests|models|samples|rows|clients))",
    re.I,
)


def parse_resume(text: str) -> dict:
    lines = [ln.strip() for ln in text.splitlines()]
    nonempty = [ln for ln in lines if ln]

    # name: first short line without digits/@ that is not a heading
    name = ""
    for ln in nonempty[:6]:
        if 2 <= len(ln.split()) <= 5 and not re.search(r"[\d@:/]", ln) and not any(
            rx.match(ln) for rx in _HEADING_RX.values()
        ):
            name = ln.title() if ln.isupper() else ln
            break

    email_m = EMAIL_RX.search(text)
    email = email_m.group(0) if email_m else ""
    phone_m = PHONE_RX.search(text)
    phone = phone_m.group(0).strip() if phone_m and len(re.sub(r"\D", "", phone_m.group(0))) >= 9 else ""
    links = list(dict.fromkeys(m.group(0) for m in LINK_RX.finditer(text)))

    sections = {k: [] for k in SECTION_HEADINGS}
    current = None
    for ln in lines:
        if not ln:
            continue
        matched = None
        if len(ln) <= 45:
            for sec, rx in _HEADING_RX.items():
                if rx.match(ln):
                    matched = sec
                    break
        if matched:
            current = matched
            continue
        if current:
            sections[current].append(ln)

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "links": links,
        "sections": {k: "\n".join(v) for k, v in sections.items() if v},
    }


# ----------------------------------------------------------------------------
# Impact analysis
# ----------------------------------------------------------------------------


def impact_stats(text: str) -> dict:
    bullet_lines = [re.sub(r"^[\s•\-\*▪●‣·]+", "", ln).strip() for ln in text.splitlines()]
    bullet_lines = [ln for ln in bullet_lines if len(ln.split()) >= 4]
    metrics = sum(1 for ln in bullet_lines if METRIC_RX.search(ln))
    verbs = sum(1 for ln in bullet_lines if ln.split()[0].lower().strip(",.:;") in ACTION_VERBS)
    weak = sum(1 for ln in bullet_lines if any(p in ln.lower() for p in WEAK_PHRASES))
    return {
        "lines": len(bullet_lines),
        "metric_lines": metrics,
        "action_verb_lines": verbs,
        "weak_lines": weak,
        "word_count": len(re.findall(r"\w+", text)),
    }


# ----------------------------------------------------------------------------
# TF-IDF keyword mining
# ----------------------------------------------------------------------------


def top_keywords(resume_text: str, corpus_docs: list, n: int = 12) -> list:
    """Most distinctive terms of the resume (TF-IDF weights against a reference corpus)."""
    from sklearn.feature_extraction.text import TfidfVectorizer

    resume_text = LINK_RX.sub(" ", EMAIL_RX.sub(" ", resume_text))  # contact details are not keywords
    try:
        vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True,
                              token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z+#.\-]{2,}\b", max_features=4000)
        matrix = vec.fit_transform([resume_text] + list(corpus_docs))
    except ValueError:
        return []
    row = matrix[0].toarray().ravel()
    terms = vec.get_feature_names_out()
    order = row.argsort()[::-1]
    out = []
    for i in order:
        if row[i] <= 0:
            break
        term = terms[i]
        if any(term in o or o in term for o in out):  # avoid near duplicates ("machine", "machine learning")
            continue
        out.append(term)
        if len(out) >= n:
            break
    return out
