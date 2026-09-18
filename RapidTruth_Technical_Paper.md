# RapidTruth: A Bilingual WhatsApp-Based Health Misinformation Detection System Using Multilingual BERT and Locally-Sourced Malaysian Data

**Author:** Hazmie Lutfy Bin Sazalee
**Supervisor:** Dr. Sazalinsyah Bin Razali
**Faculty of Artificial Intelligence and Cyber Security, Universiti Teknikal Malaysia Melaka (UTeM)**

---

## Abstract

Health misinformation spreads rapidly on WhatsApp in Malaysia, often in the Malay language, yet most misinformation-detection models are trained on English, foreign datasets. This paper presents RapidTruth, a WhatsApp-native fact-checking system that classifies forwarded health messages as real or fake and returns an evidence-backed Truth Score. A fine-tuned multilingual BERT classifier is combined with retrieval-augmented evidence and a virality check. To test whether locally-sourced data improves detection, a tagged dataset of 937 claims was assembled from three sources — the global CoAID corpus, 250 confirmed Malaysian hoaxes scraped from the government portal Sebenarnya.my, and 287 hand-curated bilingual claims — and three otherwise-identical models were trained on different slices of it. The model trained on the combined data achieved 92.9% accuracy (0.927 macro-F1) overall and 95.2% on Malay-language claims, compared with 53.9% and only 17.7% for the global-only baseline. The system was deployed publicly through the WhatsApp Business Cloud API, resolving the sender-privacy limitation encountered with a self-hosted gateway.

**Keywords:** health misinformation, fake news detection, multilingual BERT, WhatsApp, Malay NLP, retrieval-augmented generation.

---

## I. Introduction

Misinformation about health — miracle cures, anti-vaccine rumours, and viral hoaxes — circulates widely on WhatsApp in Malaysia, frequently in Malay. Existing automated detectors are largely trained on English, Western datasets (e.g., COVID-19 corpora), and generalise poorly to Malaysian-language claims. This creates a gap: the population most exposed to local health misinformation is least served by available tools.

RapidTruth addresses this gap with a WhatsApp-native system requiring no app installation: a user forwards a suspicious health message — as text, image, PDF, or link — and receives a verdict (REAL / FAKE / UNCERTAIN), a Truth Score, and supporting evidence. The central research question is whether **supplementing a global dataset with locally-sourced Malaysian data measurably improves detection of Malaysian health misinformation.**

The contributions of this work are: (1) a reproducible method for collecting Malaysian health hoaxes from the official government fact-check portal; (2) a tagged bilingual dataset of 937 claims; (3) a controlled three-model experiment quantifying the effect of local data; and (4) a publicly deployed WhatsApp system built on the official Cloud API.

## II. Related Work

Fake-news detection has been widely studied using transformer models such as BERT [2]. CoAID (COVID-19 Healthcare Misinformation Dataset) [1] is a common benchmark but is English and COVID-centric. Multilingual BERT (mBERT) enables cross-lingual classification [3], but performance on low-resource languages depends heavily on in-language training data. The World Health Organization has characterised this environment as an "infodemic" [7]. Prior WhatsApp fact-checking efforts often rely on human tiplines; RapidTruth instead performs automated on-device-style classification. This work differs by explicitly measuring the contribution of locally-sourced Malay data against a global baseline under identical conditions.

## III. Methodology

### A. System Architecture

RapidTruth uses a FastAPI backend connected to WhatsApp. An incoming message is parsed to plain text (OCR for images, text extraction for PDFs, article fetching for links), classified by a fine-tuned mBERT model to produce a Truth Score = P(REAL) × 100, matched against a verified-facts database via retrieval-augmented evidence (RAG), and checked for virality using a FAISS similarity index. The composed reply is returned through the WhatsApp API.

### B. Dataset Construction

The dataset was assembled from three sources and tagged by `source`, `label` (0 = FAKE, 1 = REAL), and auto-detected `language` (Malay `ms`, English `en`, or `mixed`).

**Data sources.** CoAID [1] provided the global baseline. Malaysian hoaxes were collected reproducibly from **Sebenarnya.my** [9], the Malaysian government's official fact-check portal, via its public WordPress REST API — retrieving posts in the Health (*Kesihatan*) category tagged *PALSU* (false). Verdict phrasing (e.g., "…Adalah Tidak Benar") was stripped from each title so that the model learns the claim itself rather than the ruling. Verified true claims were hand-curated and checked against WHO, the Ministry of Health Malaysia (KKM), and CDC guidance, spread across diverse topics.

**TABLE I. DATASET COMPOSITION BY SOURCE**

| Source | Language | FAKE | REAL | Total |
|--------|----------|:----:|:----:|:-----:|
| CoAID (global) | English | 200 | 200 | 400 |
| Sebenarnya.my (local) | Malay | 250 | 0 | 250 |
| Curated (manual) | Malay + English | 110 | 177 | 287 |
| **Total** | | **560** | **377** | **937** |

**TABLE II. FULL DATASET BY LANGUAGE AND LABEL**

| Language | FAKE | REAL | Total |
|----------|:----:|:----:|:-----:|
| Malay (ms) | 328 | 132 | 460 |
| English (en) | 205 | 188 | 393 |
| Mixed | 27 | 57 | 84 |
| **Total** | **560** | **377** | **937** |

**TABLE III. PER-SOURCE LANGUAGE × LABEL BREAKDOWN**

| Source | Lang | FAKE | REAL | Total |
|--------|------|:----:|:----:|:-----:|
| CoAID | en | 177 | 137 | 314 |
| CoAID | ms | 2 | 8 | 10 |
| CoAID | mixed | 21 | 55 | 76 |
| Sebenarnya.my | ms | 245 | 0 | 245 |
| Sebenarnya.my | mixed | 5 | 0 | 5 |
| Curated | ms | 81 | 124 | 205 |
| Curated | en | 28 | 51 | 79 |
| Curated | mixed | 1 | 2 | 3 |

The curated set is ~71% Malay by design (205 of 287) and real-heavy (177 real / 110 fake) to supply verified true claims, since Sebenarnya.my publishes only debunked (fake) content. The overall corpus is 60% fake / 40% real; this imbalance is addressed during training (Section III-C).

### C. Model Training and the Three-Model Experiment

Three models were trained using the same architecture (`bert-base-multilingual-cased` [2]) and identical hyperparameters, differing **only** in training data, to isolate the effect of local data. Training used the HuggingFace Transformers library [6].

**TABLE IV. TRAINING DATA PER MODEL**

| Model | Training data | FAKE | REAL | Total | Malay / English |
|-------|---------------|:----:|:----:|:-----:|:---------------:|
| M1 | CoAID only (global) | 200 | 200 | 400 | 10 / 314 |
| M2 | Curated + Sebenarnya (local) | 360 | 177 | 537 | 450 / 79 |
| M3 | Combined (all) | 560 | 377 | 937 | 460 / 393 |

**Hyperparameters.** Maximum sequence length 256; 3 epochs; learning rate 2×10⁻⁵; batch size 8; AdamW optimizer (weight decay 0.01) with linear warmup. To counter class imbalance, a **class-weighted cross-entropy loss** (inverse class frequency) was used. Verdict thresholds: P(REAL) ≥ 0.6 → REAL, ≤ 0.4 → FAKE, otherwise UNCERTAIN.

**Evaluation protocol.** A single shared, stratified hold-out test set (15%, stratified by label × source = 141 claims: 84 fake, 57 real) was withheld from all three models. The dataset was de-duplicated on normalised text and a runtime assertion guaranteed no overlap between training and test sets (no data leakage). All three models were evaluated on this identical test set.

### D. Evidence Retrieval and Virality

A curated database of **107 verified health facts** (across 18 categories, bilingual, each attributed to WHO/KKM/CDC) supports evidence retrieval. For a given claim, medical keywords are extracted and matched against the database using PostgreSQL full-text search, with an ILIKE keyword fallback and a safe advisory default. A FAISS index [5] over sentence embeddings (`paraphrase-multilingual-MiniLM-L12-v2` [4], cosine similarity threshold 0.85) flags virally-recurring messages.

### E. Deployment

The system was initially deployed on a self-hosted gateway (Evolution API), but WhatsApp's Linked Identifier (LID) privacy masking prevented replies to third-party senders. It was migrated to the official **WhatsApp Business Cloud API** [11], with a webhook routing incoming messages to the FastAPI backend [10] and a permanent access token for stable operation, enabling public access.

## IV. Results and Discussion

**TABLE V. MODEL PERFORMANCE ON THE SHARED TEST SET (n = 141)**

| Model | Accuracy | Macro-F1 | Balanced Acc. | F1 (FAKE) | F1 (REAL) | Malay-only Acc. |
|-------|:--------:|:--------:|:-------------:|:---------:|:---------:|:---------------:|
| M1 – CoAID only | 53.9% | 0.533 | 0.537 | 0.586 | 0.480 | 17.7% |
| M2 – Local only | 68.8% | 0.649 | 0.648 | 0.766 | 0.532 | 96.8% |
| **M3 – Combined** | **92.9%** | **0.927** | **0.932** | **0.939** | **0.915** | **95.2%** |

**TABLE VI. CONFUSION MATRIX OF M3 (FAKE = POSITIVE)**

| | Predicted FAKE | Predicted REAL |
|---|:---:|:---:|
| Actual FAKE | TP = 77 | FN = 7 |
| Actual REAL | FP = 3 | TN = 54 |

M3 achieved a FAKE precision of 0.96 and recall of 0.92.

**Discussion.** The global-only model M1 reached only 53.9% accuracy and, critically, **17.7% on Malay claims — below random**. Analysis of the Malay test slice (62 claims: 47 fake, 15 real) showed M1 systematically labels unfamiliar Malay claims as REAL; its ~18% accuracy corresponds almost entirely to the genuinely-real minority, meaning it passes nearly all Malay hoaxes as true. This is precisely the failure the system must avoid.

Training on local data alone (M2) raised Malay accuracy to 96.8% but lowered overall accuracy (68.8%) and produced 32 false positives, reflecting its smaller, fake-skewed data. The combined model (M3) was best on every metric, confirming the hypothesis: **combining global and locally-sourced Malaysian data raises overall accuracy from 54% to 93% and Malay-language accuracy from 18% to 95%.** The migration to the Cloud API was verified end-to-end, with a real inbound message classified and answered automatically.

**Limitations.** The test set is modest (141 claims); curated claims are author-compiled (though source-verified); the evidence base of 107 facts is small; and results reflect a single training run. These are addressed as future work.

## V. Conclusion and Future Work

RapidTruth demonstrates that locally-sourced Malaysian data substantially improves bilingual health-misinformation detection, and that a practical WhatsApp deployment is achievable via the official Cloud API. Future work includes expanding the dataset and evidence base, a user study comparing the models with real participants, multi-seed evaluation, and robustness testing against noisy, real-world message formatting.

## References

[1] L. Cui and D. Lee, "CoAID: COVID-19 Healthcare Misinformation Dataset," *arXiv preprint arXiv:2006.00885*, 2020.

[2] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding," in *Proc. NAACL-HLT*, Minneapolis, MN, USA, 2019, pp. 4171–4186.

[3] T. Pires, E. Schlinger, and D. Garrette, "How Multilingual is Multilingual BERT?," in *Proc. 57th Annu. Meeting Assoc. Comput. Linguistics (ACL)*, Florence, Italy, 2019, pp. 4996–5001.

[4] N. Reimers and I. Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks," in *Proc. EMNLP-IJCNLP*, Hong Kong, 2019, pp. 3982–3992.

[5] J. Johnson, M. Douze, and H. Jégou, "Billion-scale similarity search with GPUs," *IEEE Trans. Big Data*, vol. 7, no. 3, pp. 535–547, 2021.

[6] T. Wolf et al., "Transformers: State-of-the-Art Natural Language Processing," in *Proc. EMNLP: System Demonstrations*, 2020, pp. 38–45.

[7] World Health Organization, "Infodemic," *WHO Health Topics*. [Online]. Available: https://www.who.int/health-topics/infodemic

[8] Ministry of Health Malaysia (KKM), "MyHealth Portal." [Online]. Available: https://www.myhealth.gov.my

[9] Malaysian Communications and Multimedia Commission (MCMC), "Sebenarnya.my — Portal for Verifying Information." [Online]. Available: https://sebenarnya.my

[10] S. Ramírez, "FastAPI: modern, fast (high-performance) web framework for building APIs with Python." [Online]. Available: https://fastapi.tiangolo.com

[11] Meta Platforms, "WhatsApp Business Platform — Cloud API." [Online]. Available: https://developers.facebook.com/docs/whatsapp/cloud-api
