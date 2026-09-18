# -*- coding: utf-8 -*-
"""Scrape Malaysian health fact-checks from sebenarnya.my (official govt portal).

Uses the site's public WordPress REST API — reproducible, no HTML scraping.

Labelling logic (this is the important part — avoids the FakeHealth mistake):
  * FAKE (0) ONLY: posts in category Kesihatan (13) tagged 'PALSU' (532).
    Sebenarnya applies the PALSU tag to every debunked hoax. The title states
    the false claim followed by a verdict phrase ("...Adalah Tidak Benar"), so
    we STRIP the verdict phrasing to keep only the bare claim — otherwise the
    model would just learn to detect the words "Tidak Benar", not the claim.

We deliberately do NOT mine REAL rows here: the non-PALSU health pool mixes
official notices with untagged hoax clarifications ("Dakwaan X...", "Penjelasan
Dakwaan Y..."), which cannot be auto-labelled reliably. REAL Malay claims come
instead from the curated KKM/WHO fact list (see ml/verified_real.py).

Output: data/sebenarnya.csv  (text, label, verdict, url)   [all label=0]
Run:    python ml/scrape_sebenarnya.py
"""
import csv
import json
import os
import re
import time
import urllib.request

API = "https://sebenarnya.my/wp-json/wp/v2/posts"
CAT_HEALTH = 13
TAG_PALSU = 532
OUT = "data/sebenarnya.csv"

# Verdict phrases appended after the claim — stripped from the tail.
_SUFFIX = re.compile(
    r"\s+(adalah\s+)?(tidak\s+benar|palsu|tidak\s+sahih|"
    r"mesej\s+palsu|kandungan|dakwaan\s+palsu)"
    r"(\s+(sama\s+sekali|yang|dikitar|semula|lama|pada|tahun|\d{4}))*\s*$",
    re.I,
)
# Framing prefixes before the claim — stripped from the head.
_PREFIX = re.compile(
    r"^\s*(mesej\s+tular\s+(mengenai|berkenaan)(\s+dakwaan)?|"
    r"video\s+tular\s+(mengenai|berkenaan)?|gambar\s+tular|"
    r"dakwaan\s+bahawa|dakwaan|mesej\s+tular|mesej|makluman[:\-]?|penjelasan[:\-]?)\s+",
    re.I,
)


def _clean_html(h: str) -> str:
    h = re.sub(r"<[^>]+>", "", h)
    for a, b in [("&#039;", "'"), ("&#8216;", "'"), ("&#8217;", "'"),
                 ("&amp;", "&"), ("&quot;", '"'), ("&nbsp;", " "), ("&#8220;", '"'),
                 ("&#8221;", '"'), ("&#8211;", "-"), ("&#8230;", "...")]:
        h = h.replace(a, b)
    return re.sub(r"\s+", " ", h).strip()


def extract_claim(title: str) -> str:
    """Reduce a fact-check title to the bare claim being debunked."""
    t = _clean_html(title)
    # strip suffix then prefix, repeat once (some titles have both + nesting)
    for _ in range(2):
        t = _SUFFIX.sub("", t)
        t = _PREFIX.sub("", t)
    return t.strip(" .-")


def _get(params: str):
    req = urllib.request.Request(API + params, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r), int(r.headers.get("X-WP-Total", 0))


def _paginate(base: str, max_pages: int = 20):
    page, out = 1, []
    while page <= max_pages:
        try:
            data, total = _get(f"{base}&per_page=100&page={page}")
        except Exception as e:
            print(f"  stop at page {page}: {e}")
            break
        if not data:
            break
        out += data
        if len(out) >= total:
            break
        page += 1
        time.sleep(0.4)
    return out


def build():
    os.makedirs("data", exist_ok=True)
    rows = []  # (text, label, verdict, url)

    # ---- FAKE: health hoaxes (PALSU) ----
    print("Fetching FAKE health claims (category=Kesihatan, tag=PALSU)...")
    fake = _paginate(f"?categories={CAT_HEALTH}&tags={TAG_PALSU}&_fields=title,link")
    for p in fake:
        claim = extract_claim(p["title"]["rendered"])
        if len(claim) >= 15:
            rows.append((claim, 0, "palsu", p.get("link", "")))
    print(f"  -> {sum(1 for r in rows if r[1]==0)} FAKE claims")

    # de-dup on normalised text
    seen, out = set(), []
    for t, l, v, u in rows:
        k = " ".join(t.lower().split())
        if k not in seen:
            seen.add(k)
            out.append((t, l, v, u))

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["text", "label", "verdict", "url"])
        w.writerows(out)

    f0 = sum(1 for r in out if r[1] == 0)
    f1 = sum(1 for r in out if r[1] == 1)
    print(f"\nWrote {len(out)} rows to {OUT}  (FAKE={f0}, REAL={f1})")
    print("Next: python ml/build_experiment_data.py  (will pick this up automatically)")


if __name__ == "__main__":
    build()
