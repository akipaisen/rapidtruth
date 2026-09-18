"""
Evolution API webhook endpoint.

Evolution API sends a POST to /webhook/message whenever a user sends
a message to the RapidTruth WhatsApp number.

Payload reference: https://doc.evolution-api.com/webhooks/message
"""
import logging
from fastapi import APIRouter, Request, BackgroundTasks
from fastapi.responses import HTMLResponse, PlainTextResponse

from app.models.schemas import EvolutionMessage, VerificationResult
from app.services.whatsapp import whatsapp_client
from app.services.classifier import classifier
from app.services.rag import retrieve_evidence
from app.services.virality import virality_tracker
from app.services.media import extract_text_from_media
from app.services.url_parser import enrich_with_url_content

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/webhook", tags=["webhook"])

# In-memory store for the latest QR code (shown at /qr)
_latest_qr: str = ""

# Dedup cache — Evolution API fires the same message_id twice (sent + delivered)
_processed_ids: set[str] = set()
_MAX_CACHE = 200  # prevent unbounded growth


def _parse_event(body: dict) -> EvolutionMessage | None:
    """Extract message fields from an Evolution API webhook payload."""
    event = body.get("event", "").upper().replace(".", "_")
    if event != "MESSAGES_UPSERT":
        return None

    data = body.get("data", {})
    key = data.get("key", {})
    msg = data.get("message", {})

    # In TEST_MODE, only process messages sent from yourself to yourself
    # (WhatsApp "Message Yourself" — safe for testing on a personal number)
    from app.config import settings
    if settings.test_mode:
        if not key.get("fromMe", False):
            return None  # ignore messages from others
    else:
        if key.get("fromMe", False):
            return None  # normal mode: ignore outgoing

    text = (
        msg.get("conversation")
        or msg.get("extendedTextMessage", {}).get("text")
        or ""
    ).strip()

    # Detect media messages
    media_type = ""
    if not text:
        if "imageMessage" in msg:
            media_type = "image"
        elif "documentMessage" in msg:
            fname = msg.get("documentMessage", {}).get("fileName", "")
            if fname.lower().endswith(".pdf"):
                media_type = "document"

    if not text and not media_type:
        return None

    return EvolutionMessage(
        instance=body.get("instance", ""),
        sender=key.get("remoteJid", ""),
        message_id=key.get("id", ""),
        text=text,
        push_name=data.get("pushName", ""),
        media_type=media_type,
        raw_data=data,
    )


def _parse_cloud_event(body: dict) -> EvolutionMessage | None:
    """Extract a message from a Meta WhatsApp Cloud API webhook payload."""
    try:
        value = body["entry"][0]["changes"][0]["value"]
    except (KeyError, IndexError):
        return None

    messages = value.get("messages")
    if not messages:
        return None  # delivery/read status update, not an inbound message

    m = messages[0]
    contacts = value.get("contacts", [{}])
    push_name = contacts[0].get("profile", {}).get("name", "") if contacts else ""
    sender = m.get("from", "")          # wa_id (digits)
    message_id = m.get("id", "")
    mtype = m.get("type", "")

    text, media_type = "", ""
    if mtype == "text":
        text = m.get("text", {}).get("body", "").strip()
    elif mtype == "image":
        media_type = "image"
    elif mtype == "document":
        fname = m.get("document", {}).get("filename", "")
        if fname.lower().endswith(".pdf"):
            media_type = "document"

    if not text and not media_type:
        return None

    return EvolutionMessage(
        instance=value.get("metadata", {}).get("phone_number_id", ""),
        sender=sender,
        message_id=message_id,
        text=text,
        push_name=push_name,
        media_type=media_type,
        raw_data=m,
    )


async def _process_message(msg: EvolutionMessage):
    """Full verification pipeline — runs in background."""
    try:
        # 0. Extract text from media if needed
        text = msg.text
        if msg.media_type and not text:
            await whatsapp_client.send_text(
                msg.sender,
                "⏳ *RapidTruth* is scanning your " +
                ("image" if msg.media_type == "image" else "document") +
                "... please wait."
            )
            text = await extract_text_from_media(msg.raw_data, msg.media_type)
            if not text:
                await whatsapp_client.send_text(
                    msg.sender,
                    "❌ *RapidTruth* could not extract text from your " +
                    ("image" if msg.media_type == "image" else "document") +
                    ". Please make sure the text is clear and try again."
                )
                return

        # 1a. If message contains a URL, fetch and enrich with article content
        url_found = ""
        if text and not msg.media_type:
            text, url_found = await enrich_with_url_content(text)
            if url_found:
                await whatsapp_client.send_text(
                    msg.sender,
                    "⏳ *RapidTruth* is reading the article... please wait."
                )

        # 1. BERT classification
        truth_score, label = classifier.predict(text)

        # 2. RAG evidence retrieval
        justification = await retrieve_evidence(text)

        # 3. FAISS virality check + store
        is_viral, viral_count, similar_message = virality_tracker.check_and_store(text)

        result = VerificationResult(
            truth_score=truth_score,
            label=label,
            justification=justification,
            is_viral=is_viral,
            viral_count=viral_count,
            similar_message=similar_message,
        )

        # 4. Send reply
        reply_text = whatsapp_client.format_reply(
            sender_name=msg.push_name,
            truth_score=result.truth_score,
            label=result.label,
            justification=result.justification,
            is_viral=result.is_viral,
            viral_count=result.viral_count,
            source_url=url_found,
        )
        await whatsapp_client.send_text(msg.sender, reply_text)

        logger.info(
            "Processed [%s] sender=%s score=%.1f label=%s viral=%s",
            msg.message_id, msg.sender, truth_score, label, is_viral,
        )

    except Exception:
        logger.exception("Pipeline error for message %s", msg.message_id)


@router.get("/qr", response_class=HTMLResponse, tags=["setup"])
async def show_qr():
    """Open this page in your browser to scan the WhatsApp QR code."""
    global _latest_qr
    if not _latest_qr:
        return HTMLResponse("""
            <html><body style='font-family:sans-serif;text-align:center;padding:60px'>
            <h2>⏳ Waiting for QR code...</h2>
            <p>Make sure the RapidTruth instance is connecting in Evolution API.</p>
            <p><a href='/webhook/qr'>Refresh</a></p>
            <script>setTimeout(()=>location.reload(), 3000)</script>
            </body></html>
        """)
    return HTMLResponse(f"""
        <html><body style='font-family:sans-serif;text-align:center;padding:40px;background:#111;color:#fff'>
        <h2>📱 Scan with WhatsApp</h2>
        <p>WhatsApp → ⋮ Menu → Linked Devices → Link a Device</p>
        <img src='{_latest_qr}' style='width:300px;height:300px;border:8px solid white;border-radius:12px'/>
        <p style='color:#aaa;font-size:12px'>QR expires every 20s — page auto-refreshes</p>
        <script>setTimeout(()=>location.reload(), 18000)</script>
        </body></html>
    """)


@router.get("/message")
async def verify_webhook(request: Request):
    """Meta Cloud API webhook verification handshake (GET)."""
    from app.config import settings
    params = request.query_params
    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")
    if mode == "subscribe" and token == settings.whatsapp_verify_token:
        logger.info("Cloud API webhook verified")
        return PlainTextResponse(challenge or "")
    logger.warning("Cloud API webhook verification failed (token mismatch)")
    return PlainTextResponse("verification failed", status_code=403)


@router.post("/message")
async def receive_message(request: Request, background_tasks: BackgroundTasks):
    global _latest_qr, _processed_ids
    body = await request.json()

    # --- Meta Cloud API path ---
    if body.get("object") == "whatsapp_business_account":
        msg = _parse_cloud_event(body)
        if msg is None:
            return {"status": "ignored"}
        if msg.message_id in _processed_ids:
            return {"status": "duplicate", "message_id": msg.message_id}
        _processed_ids.add(msg.message_id)
        if len(_processed_ids) > _MAX_CACHE:
            _processed_ids.pop()
        background_tasks.add_task(_process_message, msg)
        return {"status": "queued", "message_id": msg.message_id}

    # --- Evolution API path (below) ---


    # Capture QR code events from Evolution API
    event = body.get("event", "")
    if event.upper().replace(".", "_") == "QRCODE_UPDATED":
        qr_data = body.get("data", {})
        qr_base64 = qr_data.get("qrcode", {}).get("base64", "")
        if qr_base64:
            _latest_qr = qr_base64
            logger.info("QR code updated — open http://localhost:8000/webhook/qr to scan")
        return {"status": "qr_captured"}

    # DEBUG — log every incoming event so we can diagnose filtering
    event_raw = body.get("event", "")
    data_raw = body.get("data", {})
    key_raw = data_raw.get("key", {}) if isinstance(data_raw, dict) else {}
    logger.info("WEBHOOK event=%s fromMe=%s jid=%s", event_raw, key_raw.get("fromMe"), key_raw.get("remoteJid"))

    msg = _parse_event(body)

    if msg is None:
        # Non-text or outgoing event — acknowledge and ignore
        return {"status": "ignored"}

    # Dedup — skip if already processed
    if msg.message_id in _processed_ids:
        return {"status": "duplicate", "message_id": msg.message_id}
    _processed_ids.add(msg.message_id)
    if len(_processed_ids) > _MAX_CACHE:
        _processed_ids.pop()

    # Process asynchronously so Evolution API doesn't time out
    background_tasks.add_task(_process_message, msg)
    return {"status": "queued", "message_id": msg.message_id}
