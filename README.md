# RapidTruth

**A bilingual (Malay + English) health-misinformation fact-checker that runs inside WhatsApp.**

Users forward a suspicious health message to the bot and, in a few seconds, get back a verdict
(**REAL / FAKE / UNCERTAIN**), a 0–100 **Truth Score**, and a supporting fact from a verified
database. It accepts plain text, images (OCR), PDFs, and article links — all converted to text
through one shared pipeline — and flags repeatedly forwarded ("viral") claims.

## Key result

The core finding of the project is that **local data is what matters**. Three architecturally
identical models were trained on different data and evaluated on one shared, leakage-checked
141-claim test set:

| Model | Accuracy | Macro-F1 | Balanced Acc. | Malay-only Acc. |
|---|---|---|---|---|
| M1 — CoAID only (global) | 53.9% | 0.533 | 0.537 | 17.7% |
| M2 — Local only | 68.8% | 0.649 | 0.648 | 96.8% |
| **M3 — Combined** | **92.9%** | **0.927** | **0.932** | **95.2%** |

Supplementing a global English dataset with locally-sourced Malaysian data lifts overall accuracy
from **54% → 93%**, and Malay-language accuracy from **18% → 95%**. On the combined model, the
confusion matrix (FAKE = positive) gives **precision 0.96, recall 0.92** (TP 77, FN 7, FP 3, TN 54).
A small user-experience study (n = 10) found participant uncertainty about health messages dropped
from **41.7% to under 2%** after using the bot.

## Architecture

```
User's WhatsApp
      │  (forward a health message: text / image / PDF / link)
      ▼
WhatsApp Business Cloud API  ──►  FastAPI backend (Docker)
                                    ├─ input parsing: Tesseract OCR · PyMuPDF · trafilatura
                                    ├─ classifier: fine-tuned multilingual BERT → Truth Score + verdict
                                    ├─ evidence: RAG over PostgreSQL full-text search
                                    └─ virality: FAISS similarity (sentence-transformers)
      ▲
      │  reply: verdict + Truth Score + evidence
```

See `diagrams/deployment.png` for the deployment diagram.

## Tech stack

- **Model:** fine-tuned `bert-base-multilingual-cased` (Hugging Face Transformers 4.44.2, PyTorch 2.4.1).
  Truth Score = P(REAL) × 100; a verdict is given at ≥ 0.6 confidence, otherwise UNCERTAIN.
- **Evidence (RAG):** PostgreSQL full-text search over a verified-facts table.
- **Virality:** `paraphrase-multilingual-MiniLM-L12-v2` embeddings + FAISS (cosine ≥ 0.85).
- **Metrics:** scikit-learn (F1, confusion matrix, stratified split); class-weighted cross-entropy.
- **Backend / delivery:** FastAPI + Uvicorn, PostgreSQL, Docker, WhatsApp Business Cloud API.
- **Media:** Tesseract OCR (msa+eng), PyMuPDF (PDF), trafilatura (URLs).

## Dataset

937 tagged claims assembled from three sources:

| Source | Language | Fake | Real | Total |
|---|---|---|---|---|
| CoAID (global) | English | 200 | 200 | 400 |
| Sebenarnya.my (scraped, local) | Malay | 250 | 0 | 250 |
| Curated (verified) | Malay + English | 110 | 177 | 287 |
| **Total** | 460 MY · 393 EN · 84 mixed | **560** | **377** | **937** |

Data is in `data/` and the verified-facts seed in `db/`.

## Setup

```bash
# 1. Start the database
docker compose up postgres -d

# 2. Configure secrets
cp .env.example .env     # then fill in your WhatsApp Business Cloud API token, phone number ID, verify token

# 3. Install and run
pip install -r requirements.txt
uvicorn app.main:app --port 8000     # health check at /health

# 4. Register the webhook URL in your Meta app and subscribe to the "messages" field.
```

Reproduce the experiment / retrain:

```bash
python ml/build_experiment_data.py   # builds data/dataset_full.csv
python ml/experiment.py              # trains M1/M2/M3, writes results/
python ml/train_production.py        # trains the deployable ml/model_m1 and ml/model_m3
```

> **Model weights** (`ml/model_m1`, `ml/model_m3`, ~679 MB each) are **not** tracked in git — they
> exceed GitHub's file-size limit. Regenerate them with the commands above.

## Repository structure

```
app/        FastAPI backend (webhook, classifier, RAG, virality, WhatsApp services)
ml/         dataset building, the three-model experiment, production training
db/         PostgreSQL schema + verified-facts seed (SQL dump)
data/       tagged datasets (CSV) + FAISS index
results/    experiment output (metrics, comparison)
diagrams/   architecture, flow, and results figures
docs/       final PSM2 report, IEEE technical paper, slides
tests/      functional test cases for the classifier and RAG
```

## Credits

- **Author:** Hazmie Lutfy Bin Sazalee — Bachelor of Computer Science (Artificial Intelligence) with
  Honours, Faculty of Artificial Intelligence and Cyber Security (FAIX), Universiti Teknikal Malaysia
  Melaka (UTeM).
- **Supervisor:** Ts. Dr. Sazalinsyah Bin Razali.

This was developed as an individual Final Year Project (Projek Sarjana Muda). The author built the
full system: the data pipeline and three-model experiment, the fine-tuned BERT classifier and
thresholding, the RAG evidence module, the FAISS virality tracker, the multimodal (text/image/PDF/URL)
input handling, and the WhatsApp Business Cloud API deployment.

## License

Released under the [MIT License](LICENSE).
