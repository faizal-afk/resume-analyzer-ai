"""End-to-end analysis pipeline: NLP -> TF-IDF/cosine (+SBERT) -> skill gap -> ATS score -> roadmap."""

from . import nlp, matcher
from .roles import ROLES, DEFAULT_ROLE, role_document, learn_for, FINAL_STEP
from .skills_db import display, short

W_SKILLS, W_RELEVANCE, W_STRUCTURE, W_IMPACT, W_FORMAT = 40, 20, 15, 15, 10


def _label(score: int) -> str:
    if score >= 80:
        return "Strong Match"
    if score >= 65:
        return "Good Match"
    if score >= 50:
        return "Moderate Match"
    return "Needs Work"


def _structure_score(parsed: dict) -> tuple:
    sec = parsed["sections"]
    pts, notes = 0.0, []
    checks = [
        (bool(parsed["email"]), 2, "Add a professional email address"),
        (bool(parsed["phone"]), 1.5, "Add a phone number"),
        (bool(parsed["links"]), 1.5, "Add LinkedIn / GitHub links"),
        ("summary" in sec, 2, "Add a short professional summary"),
        ("skills" in sec, 3, "Add a dedicated Skills section"),
        ("education" in sec, 2, "Add an Education section"),
        ("projects" in sec or "experience" in sec, 3, "Add Projects or Experience sections"),
    ]
    for ok, weight, note in checks:
        if ok:
            pts += weight
        else:
            notes.append(note)
    return pts / 15.0, notes  # weights sum to 15


def _impact_score(stats: dict) -> float:
    lines = max(stats["lines"], 1)
    metric_part = min(1.0, stats["metric_lines"] / max(3, lines * 0.25))
    verb_part = min(1.0, stats["action_verb_lines"] / max(3, lines * 0.5))
    weak_penalty = min(0.3, stats["weak_lines"] * 0.05)
    return max(0.0, 0.55 * metric_part + 0.45 * verb_part - weak_penalty)


def _format_score(stats: dict) -> float:
    wc = stats["word_count"]
    if 300 <= wc <= 900:
        length = 1.0
    elif wc < 300:
        length = max(0.2, wc / 300)
    else:
        length = max(0.4, 1 - (wc - 900) / 1500)
    bullets = 1.0 if stats["lines"] >= 6 else stats["lines"] / 6
    return 0.6 * length + 0.4 * bullets


def score_roles(text: str, found: set, semantic: dict = None, tfidf: dict = None) -> list:
    """Compatibility of the resume with every role (skill coverage + similarity)."""
    tfidf = tfidf or matcher.tfidf_similarity(text, {r: role_document(r) for r in ROLES})
    results = []
    for role, data in ROLES.items():
        req, nice = data["required"], data["nice"]
        weights = {k: 1.0 for k in req} | {k: 0.4 for k in nice}
        coverage = sum(w for k, w in weights.items() if k in found) / sum(weights.values())
        req_cov = sum(1 for k in req if k in found) / len(req)
        rel = matcher.calibrate_tfidf(tfidf[role])
        if semantic:
            rel = 0.5 * rel + 0.5 * matcher.calibrate_semantic(semantic[role])
        score = 0.45 * req_cov + 0.20 * coverage + 0.35 * rel
        results.append({"role": role, "score": int(round(min(score, 0.99) * 100))})
    return sorted(results, key=lambda r: r["score"], reverse=True)


def build_roadmap(missing_keys: list, nice_missing: list) -> list:
    pool = (list(missing_keys) + list(nice_missing))
    if len(missing_keys) >= 3:
        pool = list(missing_keys)  # enough real gaps; keep the plan focused on them
    slots = []
    for key in pool[:3]:
        title, bullets = learn_for(key)
        slots.append({"title": title, "bullets": bullets})
    if len(pool) > 3:  # extra gaps are folded into the last learning slot
        extra = ", ".join(display(k) for k in pool[3:6])
        slots[-1]["bullets"] = slots[-1]["bullets"][:1] + [f"Also cover: {extra}"]
    title, bullets = FINAL_STEP
    slots.append({"title": title, "bullets": bullets})
    steps = []
    for i, slot in enumerate(slots):
        start = i * 2 + 1
        steps.append({"weeks": f"Week {start}–{start + 1}", **slot})
    return steps


def rule_based_suggestions(stats: dict, parsed: dict, missing: list, structure_notes: list, role: str) -> list:
    tips = []
    if stats["metric_lines"] < max(2, stats["lines"] * 0.2):
        tips.append('Add specific project outcomes with metrics (e.g., "Improved accuracy by 12%").')
    if missing:
        names = ", ".join(display(k) for k in missing[:4])
        tips.append(f"Include missing skills where you genuinely have them: {names}. Otherwise add projects that use them.")
    if stats["action_verb_lines"] < max(3, stats["lines"] * 0.4) or stats["weak_lines"]:
        tips.append("Use strong action verbs (Built, Developed, Optimized) and drop phrases like “responsible for”.")
    tips.extend(n + "." for n in structure_notes[:2])
    tips.append(f"Tailor your resume for the {role} role: mirror its keywords in your summary and project bullets.")
    # keep the four most useful, preserving order
    seen, out = set(), []
    for t in tips:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out[:4]


def analyze_resume(text: str, target_role: str = "", job_description: str = "") -> dict:
    text = text.strip()
    parsed = nlp.parse_resume(text)
    found_keys = nlp.extract_skills(text)
    found = set(found_keys)
    stats = nlp.impact_stats(text)

    role_docs = {r: role_document(r) for r in ROLES}
    tfidf = matcher.tfidf_similarity(text, role_docs)
    semantic = matcher.semantic_similarity(text, role_docs)
    roles = score_roles(text, found, semantic, tfidf)

    target = target_role if target_role in ROLES else roles[0]["role"]
    data = ROLES[target]
    required = list(data["required"])

    # Optional job description: its skills become the requirement list, its text the relevance target
    jd_text = (job_description or "").strip()
    jd_used = False
    if len(jd_text) > 60:
        jd_skills = nlp.extract_skills(jd_text)
        if len(jd_skills) >= 3:
            jd_used = True
            required = [k for k in data["required"] if k in jd_skills] + [k for k in jd_skills if k not in data["required"]]

    matched = [k for k in required if k in found]
    missing = [k for k in required if k not in found]
    nice_missing = [k for k in data["nice"] if k not in found]

    # ---- relevance of resume text to the target (TF-IDF cosine, optionally semantic) ----
    target_doc = jd_text if jd_used else role_docs[target]
    if jd_used:
        t_cos = matcher.tfidf_similarity(text, {"jd": target_doc})["jd"]
        s_cos = (matcher.semantic_similarity(text, {"jd": target_doc}) or {}).get("jd")
    else:
        t_cos, s_cos = tfidf[target], (semantic or {}).get(target)
    relevance = matcher.calibrate_tfidf(t_cos)
    if s_cos is not None:
        relevance = 0.5 * relevance + 0.5 * matcher.calibrate_semantic(s_cos)

    skill_cov = len(matched) / max(len(required), 1)
    structure, structure_notes = _structure_score(parsed)
    impact = _impact_score(stats)
    fmt = _format_score(stats)

    breakdown = [
        {"name": "Skill match", "score": round(skill_cov * W_SKILLS, 1), "max": W_SKILLS},
        {"name": "Keyword relevance", "score": round(relevance * W_RELEVANCE, 1), "max": W_RELEVANCE},
        {"name": "Resume structure", "score": round(structure * W_STRUCTURE, 1), "max": W_STRUCTURE},
        {"name": "Impact & action verbs", "score": round(impact * W_IMPACT, 1), "max": W_IMPACT},
        {"name": "Length & formatting", "score": round(fmt * W_FORMAT, 1), "max": W_FORMAT},
    ]
    ats = int(round(sum(b["score"] for b in breakdown)))
    ats = max(0, min(ats, 100))

    top_role_score = next(r["score"] for r in roles if r["role"] == target)
    points = [
        {"type": "good" if top_role_score >= 70 else "info",
         "text": "High role compatibility" if top_role_score >= 70 else "Moderate role compatibility"},
        {"type": "good" if skill_cov >= 0.6 else "warn",
         "text": "Key skills are well aligned" if skill_cov >= 0.6 else "Several key skills are not covered"},
        {"type": "warn" if missing else "good",
         "text": f"{len(missing)} important skill{'s' if len(missing) != 1 else ''} missing" if missing
         else "No important skills missing"},
        {"type": "info", "text": "Resume can be further improved" if ats < 95 else "Resume is highly optimized"},
    ]

    radar_keys = required[:8]
    skills_block = {
        "found": [display(k) for k in found_keys],
        "matched": [{"key": k, "name": display(k)} for k in matched],
        "missing": [{"key": k, "name": display(k)} for k in missing],
        "radar": [{"label": short(k), "have": k in found} for k in radar_keys],
        "your_count": len(matched),
        "missing_count": len(missing),
    }

    return {
        "ok": True,
        "resume_text": text,
        "parsed": parsed,
        "target_role": target,
        "auto_role": not (target_role in ROLES),
        "jd_used": jd_used,
        "ats": {"score": ats, "label": _label(ats), "breakdown": breakdown},
        "summary_points": points,
        "roles": roles[:6],
        "skills": skills_block,
        "keywords": nlp.top_keywords(text, list(role_docs.values())),
        "suggestions": rule_based_suggestions(stats, parsed, missing, structure_notes, target),
        "suggestion_source": "rules",
        "roadmap": build_roadmap(missing, nice_missing),
        "stats": stats,
        "semantic_used": semantic is not None,
        "tfidf_cosine": round(t_cos, 3),
    }
