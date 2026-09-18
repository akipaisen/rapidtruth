import httpx
from app.config import settings


class WhatsAppClient:
    """Sends WhatsApp messages via either Evolution API or Meta Cloud API."""

    def __init__(self):
        self._base = f"{settings.evolution_api_url}/message/sendText/{settings.evolution_instance}"
        self._headers = {
            "apikey": settings.evolution_api_key,
            "Content-Type": "application/json",
        }

    async def send_text(self, to: str, text: str) -> dict:
        """Dispatch to the configured provider."""
        from app.config import settings
        if settings.whatsapp_provider == "cloud":
            return await self._send_cloud(to, text)
        return await self._send_evolution(to, text)

    async def _send_cloud(self, to: str, text: str) -> dict:
        """Send a text message via Meta WhatsApp Cloud API (Graph API)."""
        import logging
        from app.config import settings
        # Cloud API webhooks deliver the sender as a plain wa_id (digits).
        number = to.split("@")[0] if "@" in to else to
        url = (f"https://graph.facebook.com/{settings.whatsapp_graph_version}"
               f"/{settings.whatsapp_phone_number_id}/messages")
        headers = {
            "Authorization": f"Bearer {settings.whatsapp_cloud_token}",
            "Content-Type": "application/json",
        }
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": number,
            "type": "text",
            "text": {"preview_url": False, "body": text},
        }
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.post(url, json=payload, headers=headers)
            if not response.is_success:
                logging.getLogger(__name__).error(
                    "Cloud send failed %s — body: %s — to: %s",
                    response.status_code, response.text, number,
                )
            response.raise_for_status()
            return response.json()

    async def _send_evolution(self, to: str, text: str) -> dict:
        from app.config import settings
        # @lid is WhatsApp's Linked Device ID format. In TEST_MODE (messaging
        # yourself) it resolves to your own number. In production a real sender
        # arrives as @lid, so reply to that JID directly (Evolution routes it).
        if to.endswith("@lid"):
            if settings.test_mode:
                number = settings.whatsapp_self_number
            else:
                number = to  # send back to the sender's @lid JID
        else:
            # Strip @s.whatsapp.net — Evolution expects plain number for normal JIDs
            number = to.split("@")[0]
        # Evolution API v1.8.2 sendText format
        payload = {
            "number": number,
            "options": {"delay": 500, "presence": "composing"},
            "textMessage": {"text": text},
        }
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.post(self._base, json=payload, headers=self._headers)
            if not response.is_success:
                import logging
                logging.getLogger(__name__).error(
                    "Send failed %s — body: %s — payload number: %s",
                    response.status_code, response.text, number
                )
            response.raise_for_status()
            return response.json()

    def format_reply(self, sender_name: str, truth_score: float, label: str,
                     justification: str, is_viral: bool, viral_count: int,
                     source_url: str = "") -> str:
        emoji = "✅" if label == "REAL" else "❌" if label == "FAKE" else "⚠️"
        lines = [
            f"🔍 *RapidTruth Health Check*",
            f"",
            f"{emoji} *Verdict:* {label}",
            f"📊 *Truth Score:* {truth_score:.0f}%",
            f"",
            f"📋 *Evidence:*",
            f"{justification}",
        ]
        if source_url:
            lines += [f"", f"🔗 *Source:* {source_url}"]
        if is_viral:
            lines += [
                f"",
                f"🚨 *Virality Alert!*",
                f"This message has been circulating widely — seen ~{viral_count} time(s) before.",
                f"Do not forward without verification.",
            ]
        lines += ["", "_Powered by RapidTruth — Tidak Pasti Jangan Kongsi_"]
        return "\n".join(lines)


whatsapp_client = WhatsAppClient()
