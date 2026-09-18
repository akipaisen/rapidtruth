from pydantic import BaseModel
from typing import Any


# ── Evolution API webhook payload ────────────────────────────────────────────

class EvolutionMessage(BaseModel):
    """Minimal fields extracted from an Evolution API MESSAGE_RECEIVED event."""
    instance: str
    sender: str        # WhatsApp JID, e.g. "60123456789@s.whatsapp.net"
    message_id: str
    text: str
    push_name: str = ""
    media_type: str = ""    # "image" | "document" | "" for plain text
    raw_data: dict = {}     # full Evolution API data payload for media download


# ── Internal pipeline result ──────────────────────────────────────────────────

class VerificationResult(BaseModel):
    truth_score: float          # 0.0 – 100.0
    label: str                  # "REAL" | "FAKE" | "UNCERTAIN"
    justification: str          # RAG-sourced evidence sentence
    is_viral: bool
    viral_count: int            # how many times a similar message was seen
    similar_message: str = ""   # nearest match from FAISS index
