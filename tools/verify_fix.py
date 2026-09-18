# -*- coding: utf-8 -*-
"""Verify OCR cleaning flips the noisy garlic tweet back to FAKE."""
import asyncio, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from app.services.media import clean_ocr_text
from app.services.classifier import classifier
from app.services.rag import retrieve_evidence

# Approximate raw OCR of the tweet screenshot (chrome + claim)
NOISY = ("SAFO NYAME HERBAL Follow @safonyameherbal\n"
         "For the sake of cancers, daily intake of clove of garlic or ginger or dandelion "
         "is highly recommended. Once chronic inflammation is eliminated, you have reduced "
         "your cancer risk by almost 90%\n"
         "10:49 am 23 Jul 2025 39.2K Views")

async def main():
    cleaned = clean_ocr_text(NOISY)
    print("RAW OCR:", repr(NOISY[:60]), "...")
    print("CLEANED:", cleaned)
    print("-" * 40)
    score, label = classifier.predict(cleaned)
    ev = await retrieve_evidence(cleaned)
    print(f"VERDICT: {label}  |  Truth Score: {score:.1f}%")
    print("EVIDENCE:", ev[:120])
    # also show what the OLD (uncleaned) text would have scored
    s2, l2 = classifier.predict(NOISY)
    print(f"(uncleaned would be: {l2} {s2:.1f}%)")

asyncio.run(main())
