# -*- coding: utf-8 -*-
"""Build the tagged master dataset for the PSM2 three-model experiment.

Emits data/dataset_full.csv with columns:  text, label, source, lang

  label : 0 = FAKE, 1 = REAL
  source: 'coaid'      -> CoAID (US/global, COVID-heavy)  -> used by Model 1
          'manual'     -> hand-curated bilingual claims    -> used by Model 2
          'sebenarnya' -> scraped from sebenarnya.my (MY)  -> used by Model 2
  lang  : 'ms' | 'en' | 'mixed'  (auto-detected)

The three experiment datasets are then derived by source:
  M1 (CoAID only)          = source == 'coaid'
  M2 (manual EN+MY only)   = source in {'manual','sebenarnya'}
  M3 (mix)                 = all rows

Run:  python ml/build_experiment_data.py
"""
import csv
import os
import random
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))

from ml.langdetect import detect
from ml import prepare_coaid as pc
from ml import verified_real as vr

OUT = "data/dataset_full.csv"
SEBENARNYA_CSV = "data/sebenarnya.csv"  # produced by ml/scrape_sebenarnya.py
random.seed(42)


def _rows(texts, label, source):
    return [(t.strip(), label, source) for t in texts if t and t.strip()]


def build():
    os.makedirs("data", exist_ok=True)
    rows = []  # (text, label, source)

    # 1. CoAID (global) — downloaded live
    coaid_fake = pc.fetch_coaid(pc.COAID_FILES["fake_claims"], label=0, max_rows=200)
    coaid_real = pc.fetch_coaid(pc.COAID_FILES["real_claims"], label=1, max_rows=200)
    rows += [(t, l, "coaid") for t, l in coaid_fake + coaid_real]

    # 2. Hand-curated bilingual claims
    rows += _rows(pc.MALAY_FAKE, 0, "manual")
    rows += _rows(pc.MALAY_REAL, 1, "manual")
    rows += _rows(pc.ENGLISH_REAL_ARTICLES, 1, "manual")
    rows += _rows(pc.DIVERSE_FAKE, 0, "manual")
    rows += _rows(pc.DIVERSE_REAL, 1, "manual")
    rows += _rows(pc.EXTRA_MALAY_FAKE, 0, "manual")
    rows += _rows(pc.EXTRA_MALAY_REAL, 1, "manual")
    rows += _rows(pc.SOFT_FAKE, 0, "manual")
    rows += _rows(pc.SOFT_REAL, 1, "manual")
    rows += [(t, l, "manual") for t, l in vr.rows()]  # curated KKM/WHO REAL facts

    # 3. Sebenarnya.my (Malaysian govt fact-check) — optional, if scraped
    if os.path.exists(SEBENARNYA_CSV):
        with open(SEBENARNYA_CSV, encoding="utf-8") as f:
            n0 = len(rows)
            for r in csv.DictReader(f):
                t = (r.get("text") or "").strip()
                if t:
                    rows.append((t, int(r["label"]), "sebenarnya"))
            print(f"  Loaded {len(rows) - n0} rows from {SEBENARNYA_CSV}")
    else:
        print(f"  (No {SEBENARNYA_CSV} yet — run ml/scrape_sebenarnya.py to add local data)")

    # 4. De-duplicate on normalised text (exact) before writing
    seen, deduped = set(), []
    for t, l, s in rows:
        key = " ".join(t.lower().split())
        if key not in seen:
            seen.add(key)
            deduped.append((t, l, s))
    dropped = len(rows) - len(deduped)
    rows = deduped

    # 5. Tag language + write
    random.shuffle(rows)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["text", "label", "source", "lang"])
        for t, l, s in rows:
            w.writerow([t, l, s, detect(t)])

    _report(rows, dropped)


def _report(rows, dropped):
    from collections import Counter
    src = Counter(s for _, _, s in rows)
    lab = Counter(l for _, l, _ in rows)
    lang = Counter(detect(t) for t, _, _ in rows)
    print(f"\nWrote {len(rows)} rows to {OUT}  (dropped {dropped} exact duplicates)")
    print(f"  Label : FAKE={lab[0]}  REAL={lab[1]}")
    print(f"  Source: " + "  ".join(f"{k}={v}" for k, v in src.items()))
    print(f"  Lang  : " + "  ".join(f"{k}={v}" for k, v in lang.items()))
    # experiment dataset sizes
    m1 = src["coaid"]
    m2 = src["manual"] + src["sebenarnya"]
    print(f"\n  M1 (CoAID only)        = {m1}")
    print(f"  M2 (manual EN+MY only) = {m2}")
    print(f"  M3 (mix)               = {len(rows)}")


if __name__ == "__main__":
    build()
