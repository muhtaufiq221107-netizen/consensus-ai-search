"""
Scientific database connector and AI synthesis engine.
Connects live to OpenAlex (250M+ works), Europe PMC / PubMed (44M+ works),
and Crossref (150M+ works) with deduplication, study-type classification,
Consensus Meter stance scoring, and evidence-grounded AI summarization.
"""

from __future__ import annotations

import concurrent.futures
import html
import math
import re
from typing import Any
from urllib.parse import quote

import requests

USER_AGENT = "ConsensusAI-Indonesia/1.0 (mailto:research@consensus-local.app)"
REQUEST_TIMEOUT = 10

# Common Indonesian-to-English academic term mapping so Indonesian queries
# retrieve international peer-reviewed journals seamlessly.
ID_TO_EN_TERMS: dict[str, str] = {
    "apakah": "",
    "benarkah": "",
    "bagaimana": "",
    "mengapa": "",
    "pengaruh": "effect of",
    "dampak": "impact of",
    "hubungan": "relationship between",
    "efektivitas": "effectiveness of",
    "manfaat": "benefits of",
    "risiko": "risk of",
    "penyebab": "causes of",
    "terhadap": "on",
    "untuk": "for",
    "pada": "in",
    "dan": "and",
    "atau": "or",
    "meningkatkan": "improve",
    "menurunkan": "reduce",
    "mengurangi": "reduce",
    "mencegah": "prevent",
    "menyebabkan": "cause",
    "tidur": "sleep",
    "kurang tidur": "sleep deprivation",
    "kafein": "caffeine",
    "kopi": "coffee",
    "kreatin": "creatine",
    "kognitif": "cognitive function",
    "otak": "brain",
    "memori": "memory",
    "kecemasan": "anxiety",
    "depresi": "depression",
    "stres": "stress",
    "olahraga": "exercise",
    "puasa intermiten": "intermittent fasting",
    "penurunan berat badan": "weight loss",
    "obesitas": "obesity",
    "diabetes": "diabetes",
    "jantung": "cardiovascular",
    "kanker": "cancer",
    "probiotik": "probiotics",
    "mikrobioma": "microbiome",
    "kesehatan mental": "mental health",
    "media sosial": "social media",
    "remaja": "adolescents",
    "anak": "children",
    "lansia": "elderly",
    "kecerdasan buatan": "artificial intelligence",
    "pembelajaran mesin": "machine learning",
    "pendidikan": "education",
    "produktivitas": "productivity",
    "perubahan iklim": "climate change",
    "polusi udara": "air pollution",
    "vaksin": "vaccine",
    "antibiotik": "antibiotic",
    "vitamin d": "vitamin D",
    "omega 3": "omega-3",
    "meditasi": "meditation",
    "kesadaran": "mindfulness",
    "kualitas tidur": "sleep quality",
    "tekanan darah": "blood pressure",
    "kolesterol": "cholesterol",
    "musik": "music",
    "baca": "reading",
}

STUDY_TYPE_PATTERNS: list[tuple[str, re.Pattern[str], int]] = [
    ("Meta-Analysis", re.compile(r"\b(meta-analysis|meta analysis|pooled analysis)\b", re.I), 95),
    ("Systematic Review", re.compile(r"\b(systematic review|prisma|cochrane review)\b", re.I), 90),
    ("RCT", re.compile(r"\b(randomized controlled trial|randomised controlled trial|double-blind|placebo-controlled|randomized trial|rct)\b", re.I), 88),
    ("Cohort Study", re.compile(r"\b(cohort study|prospective cohort|retrospective cohort|longitudinal study|follow-up study)\b", re.I), 78),
    ("Clinical Trial", re.compile(r"\b(clinical trial|phase [i123]+|intervention study|crossover trial)\b", re.I), 80),
    ("Observational", re.compile(r"\b(cross-sectional|observational study|case-control|epidemiological|survey study)\b", re.I), 68),
    ("Animal / In-Vitro", re.compile(r"\b(mice|rats|murine|in vitro|in vivo|cell line|zebrafish|rodent)\b", re.I), 55),
    ("Literature Review", re.compile(r"\b(narrative review|scoping review|literature review|overview|state of the art)\b", re.I), 65),
]

POSITIVE_CUES = re.compile(
    r"\b(significantly improved?|improves?|increased?|effective|efficacy|beneficial|associated with improved|"
    r"reduced? (?:symptoms|risk|mortality|anxiety|depression|weight|pain|inflammation)|"
    r"positive effect|supports? the|demonstrates? that|enhances?|protective effect|promotes?|"
    r"statistically significant|favorable|superior to placebo|higher performance)\b",
    re.I,
)

NEGATIVE_CUES = re.compile(
    r"\b(no significant (?:effect|difference|improvement|benefit|association)|not effective|ineffective|"
    r"failed to|did not improve|did not reduce|no evidence (?:that|of)|null effect|"
    r"harmful|adverse effect|increased risk of|worsened?|detrimental|contraindicated|no benefit)\b",
    re.I,
)

MIXED_CUES = re.compile(
    r"\b(mixed results|inconclusive|uncertain|limited evidence|small effect|modest|partially|"
    r"depends on|heterogeneity|further (?:research|studies) (?:is|are) needed|weak evidence|"
    r"may|might|possibly|suggests? potential|preliminary|conflicting)\b",
    re.I,
)

YES_NO_QUESTION_RE = re.compile(
    r"^(does|do|is|are|can|could|will|would|should|has|have|apakah|benarkah|bisakah|dapatkah|mampukah)\b|\?$",
    re.I,
)


def strip_html(text: str) -> str:
    if not text:
        return ""
    cleaned = re.sub(r"<[^>]+>", " ", text)
    cleaned = html.unescape(cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def reconstruct_openalex_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    if not inverted_index or not isinstance(inverted_index, dict):
        return ""
    words: list[tuple[int, str]] = []
    for word, positions in inverted_index.items():
        if not isinstance(positions, list):
            continue
        for pos in positions:
            words.append((pos, word))
    if not words:
        return ""
    words.sort(key=lambda item: item[0])
    return strip_html(" ".join(w for _, w in words))


def detect_query_language(query: str) -> str:
    q_lower = query.lower()
    id_markers = ("apakah", "bagaimana", "pengaruh", "dampak", "terhadap", "untuk", "pada", "efektivitas", "manfaat", "kesehatan", "tidur", "otak", "kecemasan", "penelitian")
    if any(re.search(rf"\b{m}\b", q_lower) for m in id_markers):
        return "id"
    return "en"


def build_search_query(raw_query: str) -> tuple[str, bool]:
    """Return (english_optimized_query, was_translated)."""
    q = raw_query.strip()
    if detect_query_language(q) != "id":
        return q, False

    translated = q.lower()
    # Replace multi-word phrases first, then single words
    for id_term, en_term in sorted(ID_TO_EN_TERMS.items(), key=lambda x: len(x[0]), reverse=True):
        translated = re.sub(rf"\b{re.escape(id_term)}\b", en_term, translated)
    translated = re.sub(r"[?!.,]+", " ", translated)
    translated = re.sub(r"\s+", " ", translated).strip()
    if not translated or len(translated) < 3:
        return q, False
    return translated, translated.lower() != q.lower()


def is_yes_no_question(query: str) -> bool:
    return bool(YES_NO_QUESTION_RE.search(query.strip()))


def classify_study_type(title: str, abstract: str, pub_types: list[str] | None = None) -> tuple[str, int]:
    haystack = f"{title} {abstract} {' '.join(pub_types or [])}"
    for label, pattern, rigor in STUDY_TYPE_PATTERNS:
        if pattern.search(haystack):
            return label, rigor
    if pub_types:
        joined = " ".join(pub_types).lower()
        if "review" in joined:
            return "Literature Review", 65
    return "Journal Article", 60


def extract_sample_size(abstract: str) -> str | None:
    if not abstract:
        return None
    patterns = [
        re.compile(r"\b(?:n\s*=\s*|sample of\s+|total of\s+|included\s+|involving\s+)(\d{1,3}(?:,\d{3})*|\d+)\s*(?:participants|patients|subjects|adults|children|students|individuals|trials|studies)?", re.I),
        re.compile(r"\b(\d{1,3}(?:,\d{3})*|\d+)\s+(?:participants|patients|subjects|adults|adolescents|randomized controlled trials|studies)\b", re.I),
    ]
    for pat in patterns:
        match = pat.search(abstract)
        if match:
            val = match.group(1)
            try:
                num = int(val.replace(",", ""))
                if 5 <= num <= 10_000_000:
                    return match.group(0).strip()
            except ValueError:
                pass
    return None


def split_sentences(text: str) -> list[str]:
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", text.strip())
    return [p.strip() for p in parts if len(p.strip()) > 20]


def extract_key_takeaway(title: str, abstract: str) -> str:
    if not abstract:
        return f"Research paper examining: {title}."
    sentences = split_sentences(abstract)
    if not sentences:
        return abstract[:280].strip()

    conclusion_markers = re.compile(
        r"\b(conclu|finding|result|demonstrat|showed|suggest|indicat|found that|effective|associated with|significantly|in summary|overall)\b",
        re.I,
    )
    scored: list[tuple[int, int, str]] = []
    total = len(sentences)
    for idx, sent in enumerate(sentences):
        score = 0
        if conclusion_markers.search(sent):
            score += 4
        if idx >= max(1, total - 2):
            score += 3
        if POSITIVE_CUES.search(sent) or NEGATIVE_CUES.search(sent):
            score += 2
        if re.search(r"\b(background|objective|aim|purpose|method)\b", sent[:35], re.I):
            score -= 2
        scored.append((score, idx, sent))

    scored.sort(key=lambda x: (-x[0], -x[1]))
    best = scored[0][2]
    if len(best) > 300:
        best = best[:297].rsplit(" ", 1)[0] + "..."
    return best


def classify_stance(title: str, abstract: str, query: str) -> tuple[str, float]:
    """
    Classify paper stance for Consensus Meter:
    Returns (stance, confidence) where stance is 'yes' | 'possibly' | 'no' | 'neutral'.
    """
    text = f"{title}. {extract_key_takeaway(title, abstract)} {abstract[-500:] if abstract else ''}"
    pos_hits = len(POSITIVE_CUES.findall(text))
    neg_hits = len(NEGATIVE_CUES.findall(text))
    mix_hits = len(MIXED_CUES.findall(text))

    if pos_hits == 0 and neg_hits == 0 and mix_hits == 0:
        return "neutral", 0.45

    if neg_hits > pos_hits and neg_hits >= 1:
        if pos_hits > 0 or mix_hits >= 2:
            return "possibly", 0.62
        return "no", min(0.95, 0.65 + 0.1 * neg_hits)

    if pos_hits > neg_hits:
        if mix_hits >= 2 and pos_hits == 1:
            return "possibly", 0.68
        if neg_hits > 0:
            return "possibly", 0.64
        return "yes", min(0.96, 0.68 + 0.08 * pos_hits)

    if mix_hits > 0 or (pos_hits > 0 and neg_hits > 0):
        return "possibly", 0.65

    return "neutral", 0.5


def compute_evidence_score(paper: dict[str, Any]) -> int:
    rigor = paper.get("rigor_score", 60)
    citations = paper.get("citation_count", 0) or 0
    year = paper.get("year") or 2000
    cit_boost = min(20, int(math.log10(citations + 1) * 6.5))
    recency_boost = 5 if year >= 2022 else (2 if year >= 2018 else 0)
    abstract_boost = 5 if paper.get("abstract") else -10
    return max(25, min(99, int(rigor * 0.72 + cit_boost + recency_boost + abstract_boost)))


def _fetch_openalex(query: str, per_page: int = 20, year_from: int | None = None, open_access_only: bool = False) -> list[dict[str, Any]]:
    filters: list[str] = []
    if year_from:
        filters.append(f"publication_year:>={year_from}")
    if open_access_only:
        filters.append("is_oa:true")

    params: dict[str, Any] = {
        "search": query,
        "per-page": min(per_page, 30),
        "select": "id,doi,title,publication_year,cited_by_count,abstract_inverted_index,authorships,primary_location,open_access,type,concepts,referenced_works_count",
    }
    if filters:
        params["filter"] = ",".join(filters)

    headers = {"User-Agent": USER_AGENT}
    resp = requests.get("https://api.openalex.org/works", params=params, headers=headers, timeout=REQUEST_TIMEOUT)
    resp.raise_for_status()
    data = resp.json()
    results: list[dict[str, Any]] = []
    for item in data.get("results", []):
        title = strip_html(item.get("title") or "")
        if not title:
            continue
        abstract = reconstruct_openalex_abstract(item.get("abstract_inverted_index"))
        authors = []
        for auth in (item.get("authorships") or [])[:6]:
            name = (auth.get("author") or {}).get("display_name")
            if name:
                authors.append(name)

        primary_loc = item.get("primary_location") or {}
        source_info = primary_loc.get("source") or {}
        journal = source_info.get("display_name") or "Peer-Reviewed Journal"
        oa = item.get("open_access") or {}
        pdf_url = oa.get("oa_url") or primary_loc.get("pdf_url") or primary_loc.get("landing_page_url") or ""
        doi_raw = item.get("doi") or ""
        doi = doi_raw.replace("https://doi.org/", "").replace("http://doi.org/", "").strip()
        openalex_id = (item.get("id") or "").split("/")[-1]
        concepts = [c.get("display_name") for c in (item.get("concepts") or [])[:4] if c.get("display_name")]
        pub_type = [item.get("type") or "article"]
        study_type, rigor = classify_study_type(title, abstract, pub_type)

        results.append({
            "id": openalex_id or f"oa_{abs(hash(title))}",
            "openalex_id": openalex_id,
            "source_db": "OpenAlex",
            "title": title,
            "abstract": abstract,
            "authors": authors,
            "year": item.get("publication_year"),
            "journal": journal,
            "citation_count": item.get("cited_by_count") or 0,
            "doi": doi,
            "url": f"https://doi.org/{doi}" if doi else (item.get("id") or ""),
            "pdf_url": pdf_url,
            "is_open_access": bool(oa.get("is_oa")),
            "study_type": study_type,
            "rigor_score": rigor,
            "concepts": concepts,
        })
    return results


def _fetch_europe_pmc(query: str, per_page: int = 12, year_from: int | None = None, open_access_only: bool = False) -> list[dict[str, Any]]:
    q = query
    if year_from:
        q = f"({query}) AND PUB_YEAR:[{year_from} TO 2030]"
    if open_access_only:
        q = f"({q}) AND OPEN_ACCESS:y"

    params = {
        "query": q,
        "format": "json",
        "resultType": "core",
        "pageSize": min(per_page, 20),
    }
    headers = {"User-Agent": USER_AGENT}
    resp = requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search", params=params, headers=headers, timeout=REQUEST_TIMEOUT)
    resp.raise_for_status()
    data = resp.json()
    results: list[dict[str, Any]] = []
    for item in (data.get("resultList") or {}).get("result", []):
        title = strip_html(item.get("title") or "")
        if not title:
            continue
        abstract = strip_html(item.get("abstractText") or "")
        author_str = item.get("authorString") or ""
        authors = [a.strip() for a in author_str.split(",") if a.strip()][:6]
        year_val = item.get("pubYear")
        year = int(year_val) if year_val and str(year_val).isdigit() else None
        journal = item.get("journalTitle") or ((item.get("journalInfo") or {}).get("journal") or {}).get("title") or "PubMed / Europe PMC"
        doi = (item.get("doi") or "").strip()
        pmid = item.get("pmid") or ""
        pmcid = item.get("pmcid") or ""
        is_oa = item.get("isOpenAccess") == "Y" or bool(pmcid)
        pdf_url = f"https://europepmc.org/articles/{pmcid}?pdf=render" if pmcid else ""
        url = f"https://doi.org/{doi}" if doi else (f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else f"https://europepmc.org/article/MED/{item.get('id', '')}")
        pub_types = ((item.get("pubTypeList") or {}).get("pubType")) or []
        study_type, rigor = classify_study_type(title, abstract, pub_types)

        results.append({
            "id": f"epmc_{item.get('id') or abs(hash(title))}",
            "openalex_id": "",
            "source_db": "PubMed / Europe PMC",
            "title": title,
            "abstract": abstract,
            "authors": authors,
            "year": year,
            "journal": journal,
            "citation_count": item.get("citedByCount") or 0,
            "doi": doi,
            "url": url,
            "pdf_url": pdf_url,
            "is_open_access": is_oa,
            "study_type": study_type,
            "rigor_score": rigor,
            "concepts": pub_types[:3],
        })
    return results


def _fetch_crossref(query: str, per_page: int = 10, year_from: int | None = None) -> list[dict[str, Any]]:
    params: dict[str, Any] = {
        "query": query,
        "rows": min(per_page, 15),
    }
    if year_from:
        params["filter"] = f"from-pub-date:{year_from}"

    headers = {"User-Agent": USER_AGENT}
    resp = requests.get("https://api.crossref.org/works", params=params, headers=headers, timeout=REQUEST_TIMEOUT)
    resp.raise_for_status()
    items = (resp.json().get("message") or {}).get("items", [])
    results: list[dict[str, Any]] = []
    for item in items:
        titles = item.get("title") or []
        title = strip_html(titles[0]) if titles else ""
        if not title:
            continue
        abstract = strip_html(item.get("abstract") or "")
        authors = []
        for auth in (item.get("author") or [])[:6]:
            full = f"{auth.get('given', '')} {auth.get('family', '')}".strip()
            if full:
                authors.append(full)
        date_parts = ((item.get("published-print") or item.get("published-online") or item.get("created") or {}).get("date-parts") or [[]])[0]
        year = int(date_parts[0]) if date_parts else None
        containers = item.get("container-title") or []
        journal = containers[0] if containers else "Crossref Journal"
        doi = (item.get("DOI") or "").strip()
        study_type, rigor = classify_study_type(title, abstract, [item.get("type") or ""])
        results.append({
            "id": f"cr_{doi or abs(hash(title))}",
            "openalex_id": "",
            "source_db": "Crossref",
            "title": title,
            "abstract": abstract,
            "authors": authors,
            "year": year,
            "journal": journal,
            "citation_count": item.get("is-referenced-by-count") or 0,
            "doi": doi,
            "url": f"https://doi.org/{doi}" if doi else (item.get("URL") or ""),
            "pdf_url": "",
            "is_open_access": False,
            "study_type": study_type,
            "rigor_score": rigor,
            "concepts": (item.get("subject") or [])[:3],
        })
    return results


def _deduplicate_papers(papers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen_dois: set[str] = set()
    seen_titles: set[str] = set()
    merged: list[dict[str, Any]] = []

    for p in papers:
        doi = (p.get("doi") or "").lower().strip()
        norm_title = re.sub(r"[^a-z0-9]", "", (p.get("title") or "").lower())
        if doi and doi in seen_dois:
            continue
        if norm_title and norm_title in seen_titles:
            continue
        if doi:
            seen_dois.add(doi)
        if norm_title:
            seen_titles.add(norm_title)
        merged.append(p)
    return merged


def build_consensus_meter(papers: list[dict[str, Any]]) -> dict[str, Any]:
    counts = {"yes": 0, "possibly": 0, "no": 0, "neutral": 0}
    for p in papers:
        stance = p.get("stance", "neutral")
        if stance in counts:
            counts[stance] += 1

    evaluated = counts["yes"] + counts["possibly"] + counts["no"]
    if evaluated == 0:
        return {
            "evaluated_count": 0,
            "total_count": len(papers),
            "yes_pct": 0,
            "possibly_pct": 0,
            "no_pct": 0,
            "counts": counts,
            "verdict": "exploratory",
        }

    yes_pct = round(counts["yes"] / evaluated * 100)
    possibly_pct = round(counts["possibly"] / evaluated * 100)
    no_pct = max(0, 100 - yes_pct - possibly_pct)

    if yes_pct >= 65:
        verdict = "yes"
    elif no_pct >= 60:
        verdict = "no"
    elif yes_pct + possibly_pct >= 65:
        verdict = "possibly"
    else:
        verdict = "mixed"

    return {
        "evaluated_count": evaluated,
        "total_count": len(papers),
        "yes_pct": yes_pct,
        "possibly_pct": possibly_pct,
        "no_pct": no_pct,
        "counts": counts,
        "verdict": verdict,
    }


def _call_external_llm(prompt: str, api_key: str, provider: str = "auto") -> str | None:
    """Optional external LLM enhancement if the user provides an OpenAI or Gemini API key in Settings."""
    if not api_key:
        return None
    try:
        if provider == "gemini" or api_key.startswith("AIza"):
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={quote(api_key)}"
            resp = requests.post(
                url,
                json={"contents": [{"parts": [{"text": prompt}]}]},
                timeout=15,
            )
            if resp.ok:
                candidates = resp.json().get("candidates") or []
                if candidates:
                    parts = (candidates[0].get("content") or {}).get("parts") or []
                    if parts:
                        return parts[0].get("text")
        else:
            resp = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json={
                    "model": "gpt-4o-mini",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.2,
                },
                timeout=15,
            )
            if resp.ok:
                choices = resp.json().get("choices") or []
                if choices:
                    return (choices[0].get("message") or {}).get("content")
    except Exception:
        return None
    return None


def generate_ai_synthesis(
    query: str,
    papers: list[dict[str, Any]],
    meter: dict[str, Any],
    lang: str = "id",
    llm_api_key: str = "",
) -> dict[str, Any]:
    if not papers:
        return {
            "summary": "Tidak ada jurnal yang cocok ditemukan untuk kueri ini." if lang == "id" else "No matching scientific papers were found for this query.",
            "key_takeaways": [],
            "methodology_note": "",
            "engine": "Built-in Scientific NLP Engine",
        }

    top_papers = papers[:8]
    citations_block = "\n".join(
        f"[{idx + 1}] {p['title']} ({p.get('year') or 'n.d.'}, {p['study_type']}, {p['citation_count']} citations): {p['takeaway']}"
        for idx, p in enumerate(top_papers)
    )

    if llm_api_key:
        llm_prompt = (
            f"You are Consensus AI, an objective scientific research assistant. "
            f"Respond in {'Indonesian' if lang == 'id' else 'English'}. "
            f"Synthesize the answer to: '{query}' strictly using these peer-reviewed studies with inline citations like [1], [2].\n\n"
            f"{citations_block}\n\n"
            f"Provide a concise 3-4 sentence synthesis paragraph."
        )
        llm_text = _call_external_llm(llm_prompt, llm_api_key)
        if llm_text:
            takeaways = [
                {"citation": idx + 1, "paper_id": p["id"], "study_type": p["study_type"], "text": p["takeaway"]}
                for idx, p in enumerate(top_papers[:5])
            ]
            return {
                "summary": llm_text.strip(),
                "key_takeaways": takeaways,
                "methodology_note": _build_methodology_note(papers, lang),
                "engine": "External LLM + Scientific Evidence Grounding",
            }

    # Built-in deterministic evidence-grounded synthesis engine
    verdict = meter.get("verdict", "exploratory")
    yes_pct = meter.get("yes_pct", 0)
    possibly_pct = meter.get("possibly_pct", 0)
    no_pct = meter.get("no_pct", 0)
    evaluated = meter.get("evaluated_count", 0)

    high_rigor_refs = [f"[{i + 1}]" for i, p in enumerate(top_papers) if p.get("study_type") in ("Meta-Analysis", "Systematic Review", "RCT")][:3]
    top_refs = high_rigor_refs or [f"[{i + 1}]" for i in range(min(3, len(top_papers)))]
    ref_str = " ".join(top_refs)

    if lang == "id":
        if evaluated > 0:
            if verdict == "yes":
                lead = f"Berdasarkan analisis terhadap {len(papers)} publikasi ilmiah ({yes_pct}% mendukung 'Ya', {possibly_pct}% 'Mungkin'), bukti ilmiah secara umum **mendukung** pernyataan/pertanyaan ini {ref_str}."
            elif verdict == "no":
                lead = f"Berdasarkan analisis terhadap {len(papers)} publikasi ilmiah ({no_pct}% menyatakan 'Tidak' / tidak signifikan), bukti saat ini **tidak mendukung** adanya efek signifikan {ref_str}."
            elif verdict == "possibly":
                lead = f"Berdasarkan {len(papers)} studi yang ditinjau ({yes_pct}% 'Ya', {possibly_pct}% 'Mungkin'), terdapat indikasi positif namun hasilnya **bersifat kondisional atau moderat** bergantung pada dosis, populasi, dan metode {ref_str}."
            else:
                lead = f"Literatur dari {len(papers)} studi menunjukkan hasil yang **beragam** ({yes_pct}% Ya, {possibly_pct}% Mungkin, {no_pct}% Tidak), sehingga kesimpulan pasti masih bergantung pada konteks studi {ref_str}."
        else:
            lead = f"Analisis terhadap {len(papers)} jurnal ilmiah terindeks menyoroti temuan utama terkait topik \"{query}\" {ref_str}."

        finding_sentences = []
        for idx, p in enumerate(top_papers[:3]):
            finding_sentences.append(f"{p['takeaway']} [{idx + 1}]")
        summary = f"{lead} " + " ".join(finding_sentences)
    else:
        if evaluated > 0:
            if verdict == "yes":
                lead = f"Across {len(papers)} peer-reviewed studies ({yes_pct}% Yes, {possibly_pct}% Possibly), the scientific consensus **largely supports** an affirmative answer {ref_str}."
            elif verdict == "no":
                lead = f"Across {len(papers)} peer-reviewed studies ({no_pct}% No), current evidence **does not support** a significant effect {ref_str}."
            elif verdict == "possibly":
                lead = f"Across {len(papers)} studies ({yes_pct}% Yes, {possibly_pct}% Possibly), evidence points toward a **conditional or modest** positive effect depending on population and protocol {ref_str}."
            else:
                lead = f"Evidence from {len(papers)} studies is **mixed** ({yes_pct}% Yes, {possibly_pct}% Possibly, {no_pct}% No), indicating context-dependent outcomes {ref_str}."
        else:
            lead = f"Synthesizing {len(papers)} indexed scientific publications on \"{query}\" highlights several core findings {ref_str}."

        finding_sentences = [f"{p['takeaway']} [{idx + 1}]" for idx, p in enumerate(top_papers[:3])]
        summary = f"{lead} " + " ".join(finding_sentences)

    key_takeaways = [
        {
            "citation": idx + 1,
            "paper_id": p["id"],
            "study_type": p["study_type"],
            "stance": p["stance"],
            "text": p["takeaway"],
        }
        for idx, p in enumerate(top_papers[:5])
    ]

    return {
        "summary": summary,
        "key_takeaways": key_takeaways,
        "methodology_note": _build_methodology_note(papers, lang),
        "engine": "Consensus Evidence Engine (Local NLP)",
    }


def _build_methodology_note(papers: list[dict[str, Any]], lang: str) -> str:
    type_counts: dict[str, int] = {}
    oa_count = 0
    total_citations = 0
    for p in papers:
        st = p.get("study_type", "Journal Article")
        type_counts[st] = type_counts.get(st, 0) + 1
        if p.get("is_open_access"):
            oa_count += 1
        total_citations += p.get("citation_count", 0) or 0

    top_types = ", ".join(f"{k}: {v}" for k, v in sorted(type_counts.items(), key=lambda x: -x[1])[:4])
    if lang == "id":
        return f"Distribusi studi: {top_types}. Total sitasi gabungan: {total_citations:,}. Artikel Open Access: {oa_count}/{len(papers)}."
    return f"Study mix: {top_types}. Combined citations: {total_citations:,}. Open Access articles: {oa_count}/{len(papers)}."


def search_papers(
    query: str,
    mode: str = "pro",
    year_from: int | None = None,
    study_type_filter: str | None = None,
    open_access_only: bool = False,
    min_citations: int = 0,
    sort_by: str = "relevance",
    lang: str = "id",
    llm_api_key: str = "",
) -> dict[str, Any]:
    if not query or not query.strip():
        return {"error": "Query cannot be empty."}

    search_query, was_translated = build_search_query(query)
    per_source = 28 if mode == "deep" else 18

    raw_results: list[dict[str, Any]] = []
    source_status: dict[str, str] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        fut_oa = executor.submit(_fetch_openalex, search_query, per_source, year_from, open_access_only)
        fut_epmc = executor.submit(_fetch_europe_pmc, search_query, 14 if mode == "deep" else 10, year_from, open_access_only)
        fut_cr = executor.submit(_fetch_crossref, search_query, 8, year_from)

        for name, fut in [("OpenAlex", fut_oa), ("Europe PMC", fut_epmc), ("Crossref", fut_cr)]:
            try:
                items = fut.result(timeout=REQUEST_TIMEOUT + 2)
                raw_results.extend(items)
                source_status[name] = f"ok ({len(items)})"
            except Exception as exc:
                source_status[name] = f"fallback ({type(exc).__name__})"

    deduped = _deduplicate_papers(raw_results)

    # Enrich each paper with takeaway, sample size, stance, and evidence score
    enriched: list[dict[str, Any]] = []
    for idx, p in enumerate(deduped):
        if min_citations and (p.get("citation_count") or 0) < min_citations:
            continue
        if study_type_filter and study_type_filter.lower() != "all":
            if p.get("study_type", "").lower() != study_type_filter.lower():
                continue
        if open_access_only and not p.get("is_open_access"):
            continue
        if year_from and p.get("year") and p["year"] < year_from:
            continue

        abstract = p.get("abstract") or ""
        p["takeaway"] = extract_key_takeaway(p["title"], abstract)
        p["sample_size"] = extract_sample_size(abstract)
        stance, confidence = classify_stance(p["title"], abstract, search_query)
        p["stance"] = stance
        p["stance_confidence"] = round(confidence, 2)
        p["evidence_score"] = compute_evidence_score(p)
        p["relevance_rank"] = idx
        enriched.append(p)

    # Sort
    if sort_by == "citations":
        enriched.sort(key=lambda x: -(x.get("citation_count") or 0))
    elif sort_by == "newest":
        enriched.sort(key=lambda x: (-(x.get("year") or 0), -x.get("evidence_score", 0)))
    elif sort_by == "rigor":
        enriched.sort(key=lambda x: (-x.get("evidence_score", 0), -(x.get("citation_count") or 0)))
    else:
        # Relevance + subtle quality boost for papers with abstracts & rigor
        enriched.sort(key=lambda x: (x.get("relevance_rank", 999) - (8 if x.get("abstract") else 0) - (x.get("rigor_score", 60) - 60) * 0.2))

    max_return = 30 if mode == "deep" else 20
    final_papers = enriched[:max_return]

    meter = build_consensus_meter(final_papers)
    show_meter = is_yes_no_question(query) or meter["evaluated_count"] >= 2
    synthesis = generate_ai_synthesis(query, final_papers, meter, lang=lang, llm_api_key=llm_api_key) if mode != "standard" else None

    return {
        "query": query,
        "effective_query": search_query,
        "was_translated": was_translated,
        "mode": mode,
        "total_results": len(final_papers),
        "show_meter": show_meter,
        "consensus_meter": meter,
        "ai_synthesis": synthesis,
        "papers": final_papers,
        "sources": source_status,
    }


def fetch_related_papers(openalex_id: str, title: str = "") -> list[dict[str, Any]]:
    headers = {"User-Agent": USER_AGENT}
    if openalex_id and openalex_id.startswith("W"):
        try:
            url = f"https://api.openalex.org/works/{openalex_id}"
            resp = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
            if resp.ok:
                work = resp.json()
                related_ids = (work.get("related_works") or [])[:8]
                if related_ids:
                    short_ids = "|".join(rid.split("/")[-1] for rid in related_ids)
                    r2 = requests.get(
                        "https://api.openalex.org/works",
                        params={
                            "filter": f"openalex_id:{short_ids}",
                            "select": "id,doi,title,publication_year,cited_by_count,abstract_inverted_index,authorships,primary_location,open_access,type",
                        },
                        headers=headers,
                        timeout=REQUEST_TIMEOUT,
                    )
                    if r2.ok:
                        items = []
                        for item in r2.json().get("results", []):
                            t = strip_html(item.get("title") or "")
                            if not t:
                                continue
                            abs_txt = reconstruct_openalex_abstract(item.get("abstract_inverted_index"))
                            doi = (item.get("doi") or "").replace("https://doi.org/", "").strip()
                            oa = item.get("open_access") or {}
                            st, rigor = classify_study_type(t, abs_txt, [item.get("type") or ""])
                            items.append({
                                "id": (item.get("id") or "").split("/")[-1],
                                "openalex_id": (item.get("id") or "").split("/")[-1],
                                "title": t,
                                "authors": [(a.get("author") or {}).get("display_name") for a in (item.get("authorships") or [])[:4] if (a.get("author") or {}).get("display_name")],
                                "year": item.get("publication_year"),
                                "journal": ((item.get("primary_location") or {}).get("source") or {}).get("display_name") or "Journal",
                                "citation_count": item.get("cited_by_count") or 0,
                                "doi": doi,
                                "url": f"https://doi.org/{doi}" if doi else (item.get("id") or ""),
                                "pdf_url": oa.get("oa_url") or "",
                                "is_open_access": bool(oa.get("is_oa")),
                                "study_type": st,
                                "rigor_score": rigor,
                                "takeaway": extract_key_takeaway(t, abs_txt),
                                "abstract": abs_txt,
                            })
                        if items:
                            return items
        except Exception:
            pass

    if title:
        return _fetch_openalex(title, per_page=6)
    return []


def answer_copilot_question(
    question: str,
    papers: list[dict[str, Any]],
    lang: str = "id",
    llm_api_key: str = "",
) -> dict[str, Any]:
    """Answer follow-up questions grounded in the selected paper(s) or current result set."""
    if not papers:
        return {
            "answer": "Silakan lakukan pencarian terlebih dahulu atau pilih jurnal untuk dianalisis." if lang == "id" else "Please run a search or select a paper first.",
            "citations": [],
        }

    if llm_api_key:
        context = "\n".join(
            f"[{i + 1}] {p.get('title')} ({p.get('year', 'n.d.')}) - {p.get('study_type')}: {(p.get('abstract') or p.get('takeaway') or '')[:700]}"
            for i, p in enumerate(papers[:6])
        )
        prompt = (
            f"Answer the user's scientific question in {'Indonesian' if lang == 'id' else 'English'} "
            f"using ONLY the provided papers. Cite papers using [1], [2], etc.\n"
            f"Question: {question}\n\nPapers:\n{context}"
        )
        llm_reply = _call_external_llm(prompt, llm_api_key)
        if llm_reply:
            return {"answer": llm_reply.strip(), "citations": [i + 1 for i in range(min(6, len(papers)))]}

    # Built-in grounded QA across abstracts/sentences
    q_words = set(re.findall(r"[a-zA-Z0-9]{3,}", build_search_query(question)[0].lower()))
    scored_snippets: list[tuple[int, int, dict[str, Any], str]] = []

    for idx, p in enumerate(papers[:10]):
        text = p.get("abstract") or p.get("takeaway") or p.get("title") or ""
        for sent in split_sentences(text) or [text]:
            s_lower = sent.lower()
            overlap = sum(1 for w in q_words if w in s_lower)
            if "method" in question.lower() or "metode" in question.lower():
                if re.search(r"\b(method|trial|cohort|participants|sample|randomized|design|model|data|survey)\b", s_lower):
                    overlap += 3
            elif "limit" in question.lower() or "keterbatasan" in question.lower() or "kekurangan" in question.lower():
                if re.search(r"\b(limit|bias|small|further|caution|heterogeneity|observational|confound)\b", s_lower):
                    overlap += 3
            elif "result" in question.lower() or "hasil" in question.lower() or "temuan" in question.lower() or "kesimpulan" in question.lower():
                if re.search(r"\b(found|result|conclu|showed|significant|effect|associated)\b", s_lower):
                    overlap += 3
            scored_snippets.append((overlap, -idx, p, sent))

    scored_snippets.sort(key=lambda x: (-x[0], -x[1]))
    chosen: list[tuple[int, dict[str, Any], str]] = []
    used_ids: set[str] = set()
    for _, _, p, sent in scored_snippets:
        pid = p.get("id", "")
        if pid in used_ids and len(chosen) >= 2:
            continue
        ref_num = next((i + 1 for i, item in enumerate(papers) if item.get("id") == pid), 1)
        chosen.append((ref_num, p, sent))
        used_ids.add(pid)
        if len(chosen) >= 3:
            break

    if not chosen:
        top = papers[0]
        chosen = [(1, top, top.get("takeaway") or top.get("title") or "")]

    bullets = "\n".join(f"- {sent} **[{ref}]** *({p.get('study_type', 'Study')}, {p.get('year', 'n.d.')})*" for ref, p, sent in chosen)
    if lang == "id":
        header = f"Berdasarkan bukti dari **{len(papers)}** jurnal yang sedang dimuat:"
    else:
        header = f"Based on the evidence from the **{len(papers)}** loaded study/studies:"

    return {
        "answer": f"{header}\n\n{bullets}",
        "citations": sorted({ref for ref, _, _ in chosen}),
    }
