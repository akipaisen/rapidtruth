"""
Media extraction service.

Handles image OCR (via Tesseract) and PDF text extraction (via PyMuPDF)
for WhatsApp media messages. Text messages are unaffected.

Flow:
  Evolution API webhook → download base64 media → extract text → pipeline
"""
import base64
import io
import logging
import re
import httpx

from app.config import settings

logger = logging.getLogger(__name__)

TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

_MONTHS = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
_CHROME_PATTERNS = [
    r"@\w+",                                                        # @handles
    r"\b\d+(?:[.,]\d+)?\s*[KkMm]?\s*(?:views?|likes?|retweets?|reposts?|replies|comments?|shares?)\b",  # 39.2K Views
    r"\b\d{1,2}:\d{2}\s*(?:[AaPp]\.?[Mm]\.?)?\b",                  # 10:49 am
    r"\b\d{1,2}\s+" + _MONTHS + r"[a-z]*\.?\s*\d{2,4}\b",          # 23 Jul 2025
    r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",                                # 23/07/2025
    r"\b(?:Follow(?:ing)?|Retweet|Reposted|Repost|Quote\s*Tweet|Views?|Today|Yesterday|Verified)\b",
]


def clean_ocr_text(text: str) -> str:
    """Strip social-media chrome (handles, Follow, view counts, timestamps,
    dates) from OCR'd screenshots so the classifier sees only the claim."""
    t = text
    for pat in _CHROME_PATTERNS:
        t = re.sub(pat, " ", t, flags=re.IGNORECASE)
    t = re.sub(r"[·•|]+", " ", t)        # social separators
    t = re.sub(r"[ \t]+", " ", t)        # collapse spaces
    t = re.sub(r"\n\s*\n+", "\n", t)     # collapse blank lines
    return t.strip()


async def download_media_base64(data: dict) -> tuple[str, str]:
    """Download media from Evolution API. Returns (base64_string, mime_type)."""
    url = f"{settings.evolution_api_url}/chat/getBase64FromMediaMessage/{settings.evolution_instance}"
    headers = {"apikey": settings.evolution_api_key, "Content-Type": "application/json"}
    payload = {"message": data, "convertToMp4": False}

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        result = resp.json()

    return result.get("base64", ""), result.get("mediaType", "application/octet-stream")


def extract_text_from_image_bytes(image_bytes: bytes) -> str:
    """Run Tesseract OCR on image bytes. Supports Malay + English."""
    try:
        import pytesseract
        from PIL import Image

        pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
        image = Image.open(io.BytesIO(image_bytes))
        # lang="msa+eng" = Malay + English
        text = pytesseract.image_to_string(image, lang="msa+eng").strip()
        cleaned = clean_ocr_text(text)
        logger.info("Tesseract OCR extracted %d chars (%d after cleaning)", len(text), len(cleaned))
        return cleaned
    except Exception as e:
        logger.error("Tesseract OCR failed: %s", e)
        return ""


def extract_text_from_pdf_bytes(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes using PyMuPDF."""
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        pages = [page.get_text() for page in doc]
        text = "\n".join(pages).strip()
        logger.info("PDF extraction: %d pages, %d characters", len(pages), len(text))
        return text[:4000]  # cap for BERT
    except Exception as e:
        logger.error("PDF extraction failed: %s", e)
        return ""


async def extract_text_from_media(data: dict, media_type: str) -> str:
    """
    Download and extract text from an image or document message.
    Returns extracted text, or empty string on failure.
    Text messages bypass this entirely — existing behaviour unchanged.
    """
    msg = data.get("message", {})

    # Caption typed by the user alongside the media
    if media_type == "image":
        caption = msg.get("imageMessage", {}).get("caption", "").strip()
    else:
        caption = msg.get("documentMessage", {}).get("caption", "").strip()

    try:
        b64, mime = await download_media_base64(data)
        if not b64:
            logger.warning("No base64 data returned from Evolution API")
            return caption

        raw_bytes = base64.b64decode(b64)

        if media_type == "image":
            extracted = extract_text_from_image_bytes(raw_bytes)
        else:
            extracted = extract_text_from_pdf_bytes(raw_bytes)

        parts = [p for p in [caption, extracted] if p]
        return "\n".join(parts)

    except Exception as e:
        logger.error("Media extraction failed (%s): %s", media_type, e)
        return caption
