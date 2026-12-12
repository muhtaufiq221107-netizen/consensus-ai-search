"""
Literature export utilities: CSV, BibTeX, Markdown, and PDF report (via ReportLab).
"""

from __future__ import annotations

import csv
import io
import re
from typing import Any

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def export_csv(papers: list[dict[str, Any]]) -> bytes:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow([
        "Title",
        "Authors",
        "Year",
        "Journal",
        "Study Type",
        "Stance",
        "Citations",
        "Evidence Score",
        "Open Access",
        "DOI",
        "URL",
        "Key Takeaway",
    ])
    for p in papers:
        writer.writerow([
            p.get("title", ""),
            "; ".join(p.get("authors") or []),
            p.get("year") or "",
            p.get("journal", ""),
            p.get("study_type", ""),
            p.get("stance", ""),
            p.get("citation_count", 0),
            p.get("evidence_score", ""),
            "Yes" if p.get("is_open_access") else "No",
            p.get("doi", ""),
            p.get("url", ""),
            p.get("takeaway", ""),
        ])
    return buf.getvalue().encode("utf-8-sig")


def _bibtex_key(paper: dict[str, Any], idx: int) -> str:
    authors = paper.get("authors") or []
    first_author = authors[0].split()[-1] if authors else "ref"
    clean_author = re.sub(r"[^a-zA-Z0-9]", "", first_author).lower() or "ref"
    year = paper.get("year") or "nd"
    return f"{clean_author}{year}_{idx + 1}"


def export_bibtex(papers: list[dict[str, Any]]) -> bytes:
    entries: list[str] = []
    for idx, p in enumerate(papers):
        key = _bibtex_key(p, idx)
        authors = " and ".join(p.get("authors") or ["Unknown"])
        title = (p.get("title") or "").replace("{", "").replace("}", "")
        journal = (p.get("journal") or "Journal").replace("{", "").replace("}", "")
        year = p.get("year") or ""
        doi = p.get("doi") or ""
        url = p.get("url") or ""
        lines = [
            f"@article{{{key},",
            f"  author = {{{authors}}},",
            f"  title = {{{{{title}}}}},",
            f"  journal = {{{journal}}},",
        ]
        if year:
            lines.append(f"  year = {{{year}}},")
        if doi:
            lines.append(f"  doi = {{{doi}}},")
        if url:
            lines.append(f"  url = {{{url}}},")
        lines.append("}")
        entries.append("\n".join(lines))
    return "\n\n".join(entries).encode("utf-8")


def export_markdown(query: str, synthesis: dict[str, Any] | None, papers: list[dict[str, Any]]) -> bytes:
    lines = [
        f"# Literature Review: {query or 'Saved Collection'}",
        "",
        f"**Total Papers:** {len(papers)}",
        "",
    ]
    if synthesis and synthesis.get("summary"):
        lines.extend([
            "## AI Consensus Synthesis",
            "",
            synthesis["summary"].replace("**", ""),
            "",
        ])
        if synthesis.get("methodology_note"):
            lines.append(f"> {synthesis['methodology_note']}")
            lines.append("")

    lines.append("## Evidence Table & Papers")
    lines.append("")
    for idx, p in enumerate(papers, start=1):
        authors = ", ".join((p.get("authors") or [])[:4]) or "Unknown authors"
        lines.extend([
            f"### [{idx}] {p.get('title', 'Untitled')}",
            f"- **Authors:** {authors}",
            f"- **Journal / Year:** {p.get('journal', 'Journal')} ({p.get('year') or 'n.d.'})",
            f"- **Study Type:** {p.get('study_type', 'Article')} | **Citations:** {p.get('citation_count', 0)} | **Stance:** {p.get('stance', 'neutral').upper()}",
            f"- **Key Takeaway:** {p.get('takeaway', '')}",
            f"- **Link / DOI:** {p.get('url') or p.get('doi') or '-'}",
            "",
        ])
    return "\n".join(lines).encode("utf-8")


def _safe_xml(text: str) -> str:
    return (
        str(text or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def export_pdf(query: str, synthesis: dict[str, Any] | None, papers: list[dict[str, Any]]) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=42, rightMargin=42, topMargin=42, bottomMargin=42)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("TitleCustom", parent=styles["Heading1"], fontSize=16, textColor=colors.HexColor("#0F5132"), spaceAfter=10)
    h2_style = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontSize=12, textColor=colors.HexColor("#114B5F"), spaceBefore=10, spaceAfter=6)
    body_style = ParagraphStyle("BodyCustom", parent=styles["BodyText"], fontSize=9.5, leading=13, spaceAfter=6)
    meta_style = ParagraphStyle("MetaCustom", parent=styles["BodyText"], fontSize=8.5, textColor=colors.HexColor("#4B5563"), leading=11, spaceAfter=4)

    story: list[Any] = [
        Paragraph(_safe_xml(f"Consensus AI - Literature Report: {query or 'Saved Collection'}"), title_style),
        Paragraph(_safe_xml(f"Total Studies Analyzed: {len(papers)}"), meta_style),
        Spacer(1, 6),
    ]

    if synthesis and synthesis.get("summary"):
        story.append(Paragraph("AI Consensus Synthesis", h2_style))
        clean_summary = synthesis["summary"].replace("**", "")
        story.append(Paragraph(_safe_xml(clean_summary), body_style))
        if synthesis.get("methodology_note"):
            story.append(Paragraph(_safe_xml(synthesis["methodology_note"]), meta_style))
        story.append(Spacer(1, 8))

    story.append(Paragraph("Peer-Reviewed Studies", h2_style))
    for idx, p in enumerate(papers, start=1):
        authors = ", ".join((p.get("authors") or [])[:4]) or "Unknown authors"
        story.append(Paragraph(_safe_xml(f"[{idx}] {p.get('title', 'Untitled')}"), ParagraphStyle("PaperTitle", parent=body_style, fontName="Helvetica-Bold", spaceAfter=2)))
        story.append(Paragraph(_safe_xml(f"{authors} | {p.get('journal', 'Journal')} ({p.get('year') or 'n.d.'}) | {p.get('study_type', 'Article')} | Citations: {p.get('citation_count', 0)}"), meta_style))
        if p.get("takeaway"):
            story.append(Paragraph(_safe_xml(f"Takeaway: {p['takeaway']}"), body_style))
        if p.get("url"):
            story.append(Paragraph(_safe_xml(f"Link: {p['url']}"), meta_style))
        story.append(Spacer(1, 5))

    doc.build(story)
    return buf.getvalue()
