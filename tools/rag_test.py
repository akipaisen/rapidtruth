# -*- coding: utf-8 -*-
import asyncio, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from app.services.rag import retrieve_evidence

async def main():
    tests = [
        "WHO recommends adults do at least 150 minutes of moderate physical activity per week to reduce cardiovascular disease and diabetes risk.",
        "Learn how to spot health misinformation and red flags on social media platforms like TikTok.",
    ]
    for t in tests:
        ev = await retrieve_evidence(t)
        print("IN:", t[:55])
        print("EV:", ev[:130])
        print("-")

asyncio.run(main())
