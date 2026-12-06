"""Similarity engines: TF-IDF + cosine similarity, plus optional Sentence-Transformers semantic matching."""

import logging
import os

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

log = logging.getLogger(__name__)

_SBERT_MODEL_NAME = os.getenv("SBERT_MODEL", "all-MiniLM-L6-v2")
_sbert = None
_sbert_failed = False


def tfidf_similarity(resume: str, docs: dict) -> dict:
    """Cosine similarity between the resume and each document (role / job description).

    The vectorizer is fitted on the resume plus all documents so IDF reflects the shared corpus.
    Returns raw cosine values in [0, 1].
    """
    names = list(docs)
    corpus = [resume] + [docs[n] for n in names]
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True,
                          token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z+#.\-]{1,}\b")
    matrix = vec.fit_transform(corpus)
    sims = cosine_similarity(matrix[0:1], matrix[1:]).ravel()
    return {n: float(s) for n, s in zip(names, sims)}


def _get_sbert():
    """Lazy-load Sentence-Transformers; returns None if unavailable (it is optional)."""
    global _sbert, _sbert_failed
    if _sbert is not None or _sbert_failed:
        return _sbert
    if os.getenv("USE_SBERT", "auto").lower() in ("0", "false", "no", "off"):
        _sbert_failed = True
        return None
    try:
        from sentence_transformers import SentenceTransformer

        _sbert = SentenceTransformer(_SBERT_MODEL_NAME)
        log.info("Loaded SBERT model %s", _SBERT_MODEL_NAME)
    except Exception as exc:  # ImportError, offline model download, etc.
        _sbert_failed = True
        log.info("Semantic matching disabled (%s)", type(exc).__name__)
    return _sbert


def semantic_available() -> bool:
    return _get_sbert() is not None


def semantic_similarity(resume: str, docs: dict):
    """Cosine similarity of SBERT embeddings, or None when Sentence-Transformers is unavailable."""
    model = _get_sbert()
    if model is None:
        return None
    names = list(docs)
    try:
        emb = model.encode([resume[:5000]] + [docs[n] for n in names], normalize_embeddings=True)
    except Exception:
        log.exception("SBERT encoding failed")
        return None
    sims = np.asarray(emb[1:]) @ np.asarray(emb[0])
    return {n: float(s) for n, s in zip(names, sims)}


# Calibration: raw cosine values are small for long resume vs short descriptions,
# so map them onto a 0-1 "relevance" scale (heuristic, documented in README).
def calibrate_tfidf(c: float) -> float:
    return float(min(1.0, max(0.0, c / 0.25)))


def calibrate_semantic(c: float) -> float:
    return float(min(1.0, max(0.0, (c - 0.10) / 0.50)))
