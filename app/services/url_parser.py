"""
URL article extraction service.

Detects URLs in WhatsApp messages, fetches the page, and extracts
clean article text for fact-checking. Existing text/image/PDF
pipelines are unaffected.
"""
import logging
import re

logger = logging.getLogger(__name__)

# Matches http/https URLs
_URL_PATTERN = re.compile(r"https?://[^\s]+", re.IGNORECASE)


def extract_urls(text: str) -> list[str]:
    return _URL_PATTERN.findall(text)


async def fetch_article_text(url: str) -> str:
    """Fetch a URL and return clean article text using trafilatura."""
    try:
        import trafilatura
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            logger.warning("Could not fetch URL: %s", url)
            return ""
        text = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=False,
            no_fallback=False,
        )
        if not text:
            logger.warning("No article text extracted from: %s", url)
            return ""
        logger.info("Extracted %d chars from %s", len(text), url)
        return text[:4000]  # cap for BERT
    except Exception as e:
        logger.error("URL fetch failed for %s: %s", url, e)
        return ""


async def enrich_with_url_content(text: str) -> tuple[str, str]:
    """
    If text contains a URL, fetch and append article content.
    Returns (enriched_text, url_found).
    If no URL or fetch fails, returns original text unchanged.
    """
    urls = extract_urls(text)
    if not urls:
        return text, ""

    url = urls[0]  # use first URL
    article = await fetch_article_text(url)
    if not article:
        return text, url

    # Strip the raw URL from the message and combine with article text
    clean_message = _URL_PATTERN.sub("", text).strip()
    parts = [p for p in [clean_message, article] if p]
    enriched = "\n".join(parts)
    return enriched, url
