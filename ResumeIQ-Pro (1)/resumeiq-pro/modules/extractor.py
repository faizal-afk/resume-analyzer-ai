"""Resume text extraction from PDF (PDFPlumber), DOCX (python-docx) and TXT.

Files are processed fully in memory; nothing is written to disk.
"""

import io
import logging
import os

log = logging.getLogger(__name__)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}


class ExtractionError(Exception):
    """Raised with a user-safe message when a file cannot be read."""


def _from_pdf(data: bytes) -> str:
    import pdfplumber

    parts = []
    with pdfplumber.open(io.BytesIO(data)) as pdf:
        for page in pdf.pages[:10]:  # resumes are short; cap pages
            parts.append(page.extract_text() or "")
    return "\n".join(parts)


def _from_docx(data: bytes) -> str:
    from docx import Document

    doc = Document(io.BytesIO(data))
    lines = [p.text for p in doc.paragraphs]
    for table in doc.tables:  # many templates keep skills in tables
        for row in table.rows:
            for cell in row.cells:
                lines.append(cell.text)
    return "\n".join(lines)


def _from_txt(data: bytes) -> str:
    for enc in ("utf-8", "utf-16", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore")


def extract_text(filename: str, data: bytes) -> str:
    ext = os.path.splitext(filename or "")[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ExtractionError("Unsupported file type. Please upload a PDF, DOCX or TXT resume.")
    try:
        if ext == ".pdf":
            text = _from_pdf(data)
        elif ext == ".docx":
            text = _from_docx(data)
        else:
            text = _from_txt(data)
    except ExtractionError:
        raise
    except Exception:  # corrupted / encrypted / unexpected format
        log.exception("Failed to extract text from %s", filename)
        raise ExtractionError("Could not read this file. It may be corrupted or password protected.")

    text = text.replace("\x00", " ").strip()
    if len(text) < 80:
        raise ExtractionError(
            "Very little text was found. If this is a scanned image PDF, please upload a text based PDF or DOCX."
        )
    return text
