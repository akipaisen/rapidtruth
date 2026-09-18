# -*- coding: utf-8 -*-
"""Probe the FakeHealth repo to understand structure before building the dataset.
FakeHealth (Dai et al., 2020): reviews carry a 0-5 rating; rating<3 = fake, >=3 = real."""
import json, urllib.request

BASE = "https://raw.githubusercontent.com/EnyanDai/FakeHealth/master"
for name in ["dataset/reviews/HealthRelease.json", "dataset/reviews/HealthStory.json"]:
    url = f"{BASE}/{name}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read().decode("utf-8"))
        print(f"\n=== {name}: {len(data)} records ===")
        first = data[0]
        print("keys:", list(first.keys()))
        # show rating + title for a few
        ratings = [d.get("rating") for d in data if d.get("rating") is not None]
        from collections import Counter
        print("rating distribution:", dict(sorted(Counter(ratings).items())))
        for d in data[:3]:
            t = (d.get("title") or "")[:90]
            print(f"  rating={d.get('rating')} | title={t}")
    except Exception as e:
        print(f"{name} FAILED: {e}")
