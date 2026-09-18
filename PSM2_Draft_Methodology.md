# RapidTruth — PSM2 Draft: Dataset, Methodology & Evaluation

> Working draft — spitballing, not final format. Numbers are from the real
> experiment run (ml/experiment.py, 2026-07-25). We'll restructure to whatever
> chapter layout we settle on later.

---

## 1. Dataset Construction

### 1.1 Motivation

The PSM1 prototype was trained mainly on **CoAID** (COVID-19 Healthcare
Misinformation Dataset), a US-sourced, English, COVID-centric corpus. In
testing it handled English COVID claims but performed poorly on the kind of
health misinformation that actually circulates on Malaysian WhatsApp — Malay-
language claims about herbal cures, local vaccine rumours, and viral hoaxes.

The core hypothesis for PSM2 is therefore:

> **Supplementing a global dataset with locally-sourced Malaysian data will
> substantially improve detection of Malaysian health misinformation.**

To test this we built a tagged dataset from three sources and trained three
models on different slices of it (Section 3).

### 1.2 Data sources

| Source | Type | Language | Label | Count |
|--------|------|----------|-------|------:|
| **CoAID** | Global fact-check corpus (US) | English | FAKE + REAL | 400 |
| **Sebenarnya.my** | Official Malaysian govt fact-check portal | Malay | FAKE only | 250 |
| **Curated (manual)** | Hand-written verified facts + bilingual claims | Malay + English | FAKE + REAL | 287 |
| **Total** | | | | **937** |

Every row is tagged with `source` and auto-detected `language` (`ms` / `en` /
`mixed`), which is what makes the three-model split possible.

### 1.3 Collecting the Malaysian data (Sebenarnya.my)

Sebenarnya.my is the Malaysian government's official misinformation-debunking
portal (run by the Special Affairs Department, JASA). It is an authoritative,
citable source of *confirmed* Malaysian hoaxes.

Collection was automated and reproducible via the portal's public WordPress
REST API (`/wp-json/wp/v2/posts`), not fragile HTML scraping:

1. Query posts in the **Kesihatan** (Health) category (id 13) that carry the
   **PALSU** ("false") tag (id 532) — the portal stamps this tag on every
   debunked hoax. This yielded 250 confirmed-false health claims.
2. **Verdict stripping.** Sebenarnya titles state the claim followed by the
   ruling, e.g. *"Dakwaan Vaksin Mempunyai Cip ID **Adalah Tidak Benar**"*
   ("Claim that vaccines contain ID chips **is untrue**"). Training on the raw
   title would teach the model to detect the phrase *"Adalah Tidak Benar"*
   rather than the claim itself. We therefore strip the framing prefix
   (*Dakwaan*, *Mesej Tular*…) and the verdict suffix (*Adalah Tidak Benar*,
   *Palsu*…), leaving the bare claim: *"Vaksin Mempunyai Cip ID"*.

> **Why FAKE-only from Sebenarnya:** the portal's non-PALSU health posts mix
> genuine government advisories with *untagged* hoax clarifications, so they
> cannot be auto-labelled reliably. Rather than risk mislabelled data (the
> mistake that sank an earlier FakeHealth experiment, where labels tracked
> journalism quality instead of claim truth), we take only the high-confidence
> PALSU-tagged rows as FAKE and source REAL claims separately.

### 1.4 Curated verified claims (fact-checking process)

Because Sebenarnya supplies only FAKE claims, the REAL (true) side of the
Malaysian data was curated manually. Each curated REAL statement is a
well-established medical fact **verified against an authoritative source**
before inclusion:

- **WHO** guidelines (physical activity, breastfeeding, salt/sugar intake)
- **Kementerian Kesihatan Malaysia (KKM)** / myhealth.gov.my (vaccination
  schedule, dengue prevention, chronic disease management)
- **CDC** and peer-reviewed clinical guidance (screening, medication safety)

Topics were deliberately spread across nutrition, physical activity, chronic
disease, cancer screening, vaccination, maternal & child health, mental health,
and medication safety — **not** concentrated on COVID — so the model learns
"health truth" broadly rather than one topic. The curated set is **Malay-heavy
by design** (48 Malay / 20 English) to counter CoAID's English bias and reflect
the target WhatsApp audience.

### 1.5 Language composition

| Model slice | Malay (ms) | English (en) | Mixed |
|-------------|:---------:|:-----------:|:-----:|
| CoAID (global) | 10 | 314 | 76 |
| Manual + Sebenarnya (local) | 450 | 79 | 8 |
| **Full dataset** | **460** | **393** | **84** |

The local data is ~84% Malay, giving the combined dataset a near-even bilingual
balance — appropriate for Malaysia's bilingual messaging environment.

---

## 2. Labelling and How It Maps to Evaluation

Each claim carries a binary label:

- **0 = FAKE** (misinformation / debunked)
- **1 = REAL** (verified true)

For evaluation we treat **FAKE as the positive class** — the system's job is to
*catch* misinformation, so a "positive" detection is flagging a hoax. This
turns the four confusion-matrix outcomes into meaningful events:

| Outcome | Meaning | Consequence |
|---------|---------|-------------|
| **True Positive (TP)** | Hoax correctly flagged as FAKE | ✅ working as intended |
| **True Negative (TN)** | Real claim correctly passed as REAL | ✅ working as intended |
| **False Negative (FN)** | Hoax slips through as REAL | ⚠️ **worst case** — misinformation reaches the user |
| **False Positive (FP)** | Real claim wrongly flagged as FAKE | ⚠️ erodes trust, cries wolf |

From these we report **precision**, **recall**, and **F1** per class, plus
**macro-F1** and **balanced accuracy** — metrics that stay honest under class
imbalance (see 3.2).

---

## 3. Experiment Design

### 3.1 The three models

All three models are architecturally **identical** — `bert-base-multilingual-
cased`, same hyperparameters (3 epochs, lr 2e-5, max length 256, class-weighted
loss). They differ **only** in the training data, which isolates the effect of
adding local data:

| Model | Training data | n | What it represents |
|-------|--------------|--:|--------------------|
| **M1** | CoAID only | 400 | Global/off-the-shelf baseline |
| **M2** | Manual + Sebenarnya | 537 | Local-only |
| **M3** | CoAID + local (all) | 937 | Combined approach |

### 3.2 Handling class imbalance

Because fact-check portals mostly publish *debunks*, the local data is FAKE-
skewed (M2 is 67% FAKE). Two safeguards keep the comparison fair:

1. **Class-weighted loss** — the training loss weights each class by inverse
   frequency, so the model isn't rewarded for simply predicting FAKE.
2. **Imbalance-robust metrics** — we headline **macro-F1** and **balanced
   accuracy** (which average performance across both classes) rather than raw
   accuracy alone.

### 3.3 Preventing data leakage

Data leakage (test claims accidentally seen during training) would inflate
results and invalidate the comparison. Three controls prevent it:

1. **Global de-duplication** on normalised text before any split — no claim
   appears twice in the dataset.
2. **One shared, stratified hold-out test set** (15%, stratified by label ×
   source = 141 rows) is carved out first and hidden from *all three* models,
   so they are compared on identical unseen data.
3. **A hard assertion** in code that the normalised-text keys of each model's
   training set and the test set are disjoint — the run aborts if any overlap
   is detected. (All three passed.)

---

## 4. Results

### 4.1 Headline comparison

Evaluated on the shared 141-row test set (84 FAKE / 57 REAL):

| Model | Accuracy | Macro-F1 | Balanced Acc | **Malay-only Acc** |
|-------|:--------:|:--------:|:------------:|:------------------:|
| **M1** CoAID only | 53.9% | 0.533 | 0.537 | **17.7%** |
| **M2** Local only | 68.8% | 0.649 | 0.648 | **96.8%** |
| **M3** Combined | **92.9%** | **0.927** | **0.932** | **95.2%** |

### 4.2 Confusion matrix — M3 (the deployed model)

FAKE = positive class:

| | Predicted FAKE | Predicted REAL |
|---|:---:|:---:|
| **Actual FAKE** | TP = 77 | FN = 7 |
| **Actual REAL** | FP = 3 | TN = 54 |

- **FAKE precision** = 77 / (77+3) = **0.96**
- **FAKE recall** = 77 / (77+7) = **0.92**

Only 3 genuine claims wrongly flagged, only 7 hoaxes missed.

### 4.3 Discussion

1. **The global-only model fails locally.** M1 reached near-zero training loss
   (0.0017) yet only 53.9% test accuracy and **17.7% on Malay claims** — it
   memorised CoAID's English COVID claims but cannot generalise to Malaysian
   misinformation. This is a clear domain-mismatch result and the central
   justification for the project.

2. **Local data solves the local problem — but isn't enough alone.** M2 lifts
   Malay accuracy to 96.8%, but its overall accuracy (68.8%) and 32 false
   positives show that a locally-trained model, being smaller and FAKE-skewed,
   over-flags and handles English/global claims poorly.

3. **Combining global and local data is decisively best.** M3 achieves 92.9%
   overall and 95.2% on Malay claims with a clean confusion matrix — capturing
   both the breadth of CoAID and the local relevance of the Malaysian data.

**Overall finding:** adding locally-sourced Malaysian data (Sebenarnya.my +
curated bilingual claims) to a global corpus improves health-misinformation
detection from **54% → 93% overall** and from **18% → 95% on Malay-language
claims.**

---

## 5. Threats to Validity / Limitations (draft notes)

- Test set is modest (141 rows); a larger held-out set would tighten confidence.
- Curated REAL claims are author-written (though source-verified) — a fully
  independent REAL corpus would strengthen the design.
- Sebenarnya claims are debunk *titles*; real WhatsApp messages are noisier
  (emojis, branding, forwarding chrome) — the live system mitigates this with
  OCR cleaning, but robustness to noisy input remains a known limitation.
- Single run per model; reporting mean ± std over several seeds would be more
  rigorous.
