"""
RAG retrieval service.

Queries the PostgreSQL verified_facts table using full-text search.
Falls back to keyword ILIKE matching when FTS finds no match.
"""
import logging
import re
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import text

from app.config import settings

logger = logging.getLogger(__name__)

_engine = None

# Medical topic keywords — used to extract the most relevant query terms
_MEDICAL_KEYWORDS = re.compile(
    r"\b(heart|cardiac|cardiovascular|jantung|blood pressure|tekanan darah|hypertension|hipertensi"
    r"|diabetes|kencing manis|gula darah|blood sugar|insulin|ozempic|semaglutide|GLP"
    r"|cancer|kanser|tumor|tumour|chemotherapy|kemoterapi|mammogram|colorectal|cervical"
    r"|vaccine|vaksin|vaccination|imunisasi|covid|coronavirus|mpox|monkeypox|dengue|denggi"
    r"|exercise|senaman|fitness|aerobic|walking|swimming|cycling|physical activity|physical|activity"
    r"|diet|nutrition|pemakanan|calories|protein|vitamin|mineral|supplement|suplemen"
    r"|antibiotic|antibiotik|medication|ubat|medicine|drug|prescription|antimicrobial|AMR"
    r"|mental health|depression|kemurungan|anxiety|stress|psychiatric|psikiatri"
    r"|sleep|tidur|insomnia|asthma|lung|paru|respiratory"
    r"|stroke|strok|brain|otak|cholesterol|kolesterol|kidney|buah pinggang|renal"
    r"|obesity|obes|weight|berat badan|fat|lemak"
    r"|surgery|pembedahan|hospital|clinic|klinik|doctor|doktor|aesthetic|estetik"
    r"|device|peranti|MDA|NPRA|KPDN|enforcement|penguatkuasaan|raid|rampasan|seized"
    r"|HIV|AIDS|STI|STD|sexual|seksual|PrEP|contraception"
    r"|traditional|herba|herbal|herb|habbatus|honey|madu|supplement|suplemen"
    r"|garlic|bawang putih|ginger|halia|turmeric|kunyit|dandelion|moringa|soursop|sirsak"
    r"|remedy|cure|sembuh|detox|cleanse|alkaline|alkali|miracle|ajaib|natural"
    r"|inflammation|keradangan|apple cider|cuka epal"
    r"|dengue|denggi|malaria|tuberculosis|TB|hepatitis)\b",
    re.IGNORECASE,
)

_NO_EVIDENCE_MSG = (
    "Always verify health claims with trusted sources such as the World Health Organization (WHO) "
    "and the Ministry of Health Malaysia (KKM, myhealth.gov.my) before sharing or acting on them."
)


def _get_engine():
    global _engine
    if _engine is None:
        _engine = create_async_engine(settings.database_url, echo=False)
    return _engine


def _extract_medical_terms(text: str) -> str:
    """Pull medical keywords from text for a focused search query."""
    matches = _MEDICAL_KEYWORDS.findall(text)
    if matches:
        # Deduplicate, keep first 8 terms
        seen = []
        for m in matches:
            if m.lower() not in [s.lower() for s in seen]:
                seen.append(m)
            if len(seen) >= 8:
                break
        return " ".join(seen)
    return ""


async def retrieve_evidence(claim: str) -> str:
    """Return the most relevant verified-fact sentence for a given claim."""
    try:
        async with AsyncSession(_get_engine()) as session:
            # Strategy 1: Full-text search on medical keywords extracted from claim
            medical_terms = _extract_medical_terms(claim)
            query_text = medical_terms if medical_terms else claim[:300]

            if query_text.strip():
                result = await session.execute(
                    text(
                        "SELECT content, "
                        "ts_rank(to_tsvector('english', content), plainto_tsquery('english', :query)) AS rank "
                        "FROM verified_facts "
                        "WHERE to_tsvector('english', content) @@ plainto_tsquery('english', :query) "
                        "ORDER BY rank DESC "
                        "LIMIT 1"
                    ),
                    {"query": query_text},
                )
                row = result.fetchone()
                if row:
                    logger.info("RAG FTS match (rank=%.4f) for query: %s", row[1], query_text[:80])
                    return row[0]

            # Strategy 2: ILIKE keyword fallback — check each medical term individually
            if medical_terms:
                terms = medical_terms.split()
                for term in terms[:5]:
                    result = await session.execute(
                        text(
                            "SELECT content FROM verified_facts "
                            "WHERE content ILIKE :pattern "
                            "LIMIT 1"
                        ),
                        {"pattern": f"%{term}%"},
                    )
                    row = result.fetchone()
                    if row:
                        logger.info("RAG ILIKE match on term '%s'", term)
                        return row[0]

            # Strategy 3: No match — return generic advice
            logger.info("RAG: no evidence match for claim (first 80 chars): %s", claim[:80])

    except Exception as exc:
        logger.warning("RAG retrieval failed: %s", exc)

    return _NO_EVIDENCE_MSG
