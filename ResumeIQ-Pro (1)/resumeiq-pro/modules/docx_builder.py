"""Generate the downloadable optimized resume (.docx) with python-docx.

Only content found in the candidate's own resume is used; missing skills are never added as claimed skills.
"""

import io
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor, Inches

ACCENT = RGBColor(0x5B, 0x3F, 0xD6)


def _heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = ACCENT
    # bottom border line
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    pPr = p._p.get_or_add_pPr()
    border = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in {"w:val": "single", "w:sz": "6", "w:space": "1", "w:color": "5B3FD6"}.items():
        bottom.set(qn(k), v)
    border.append(bottom)
    pPr.append(border)


def _bullets(doc, block):
    for line in block.splitlines():
        line = re.sub(r"^[\s•\-\*▪●‣·]+", "", line).strip()
        if line:
            p = doc.add_paragraph(line, style="List Bullet")
            p.paragraph_format.space_after = Pt(1)


def build_resume_docx(analysis: dict, ai_summary: str = "") -> bytes:
    parsed = analysis.get("parsed", {})
    sections = parsed.get("sections", {})
    skills = analysis.get("skills", {}).get("found", [])
    role = analysis.get("target_role", "")

    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(0.7)
        s.left_margin = s.right_margin = Inches(0.8)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10.5)

    name = parsed.get("name") or "Your Name"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(name)
    r.bold = True
    r.font.size = Pt(22)
    if role:
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r2 = p2.add_run(role)
        r2.font.size = Pt(12)
        r2.font.color.rgb = ACCENT
    contact = " | ".join(x for x in [parsed.get("email"), parsed.get("phone"), *parsed.get("links", [])] if x)
    if contact:
        p3 = doc.add_paragraph(contact)
        p3.alignment = WD_ALIGN_PARAGRAPH.CENTER

    summary = ai_summary or sections.get("summary", "")
    if not summary and skills:
        summary = (f"{role or 'Technology'} candidate with hands-on experience in "
                   + ", ".join(skills[:6]) + ". Focused on building practical, well-documented projects.")
    if summary:
        _heading(doc, "Professional Summary")
        doc.add_paragraph(summary)

    if skills:
        _heading(doc, "Skills")
        doc.add_paragraph(", ".join(skills))
    elif sections.get("skills"):
        _heading(doc, "Skills")
        _bullets(doc, sections["skills"])

    for key, title in (("projects", "Projects"), ("experience", "Experience"), ("education", "Education"),
                       ("certifications", "Certifications"), ("achievements", "Achievements")):
        if sections.get(key):
            _heading(doc, title)
            _bullets(doc, sections[key])

    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()
