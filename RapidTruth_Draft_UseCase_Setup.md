# RapidTruth — PSM2 Draft: Use Case & Setup Appendix

> Working draft to sit alongside the methodology draft. Section 1 is the
> use-case description (pairs with the flowchart, Figure 1). Section 2 is the
> README-style setup appendix.

---

## 1. Use Case — Fact-check a health message

**Use case ID:** UC-01
**Actor:** WhatsApp user (any member of the public with a phone number)
**Goal:** Get a trustworthy verdict on whether a health message is real or fake.
**Trigger:** The user forwards or types a health message to the RapidTruth
WhatsApp number.

**Preconditions**
- The RapidTruth bot is running and connected to WhatsApp.
- The user has the bot's number saved or has an existing chat with it.

**Main flow (basic path)**

| Step | Actor | System |
|:----:|-------|--------|
| 1 | User forwards a health message (text, image, PDF, or link). | — |
| 2 | — | WhatsApp gateway (Evolution API) receives the message and forwards it to the FastAPI webhook. |
| 3 | — | System parses and cleans the message into plain claim text (see alternate flows for image / PDF / link). |
| 4 | — | System classifies the text with the BERT model, producing a verdict (REAL / FAKE / UNCERTAIN) and a **Truth Score = P(REAL) × 100**. |
| 5 | — | System queries the `verified_facts` database (RAG) for supporting evidence related to the claim. |
| 6 | — | System composes a reply: verdict + Truth Score + evidence. |
| 7 | — | Reply is sent back to the user on WhatsApp. |
| 8 | User reads the verdict, score, and evidence. | — |

**Postconditions**
- The user receives a verdict, Truth Score, and supporting evidence.
- The message and result are logged for monitoring.

**Alternate / exception flows**

| ID | Condition | Behaviour |
|----|-----------|-----------|
| A1 | Input is an **image** | System runs OCR to extract text, then strips social-media chrome (handles, timestamps, "Follow", view counts) before classifying (Step 4). |
| A2 | Input is a **PDF** | System extracts the text from the PDF, then continues from Step 4. |
| A3 | Input is a **link (URL)** | System fetches the page and extracts the main article text, then continues from Step 4. |
| A4 | Truth Score falls between the thresholds | Verdict is **UNCERTAIN**; the reply advises caution and points the user to trusted sources (WHO, KKM). |
| A5 | No matching evidence in the database | System returns a neutral advisory (verify with WHO / KKM, myhealth.gov.my) instead of a specific citation. |
| A6 | Message has no readable health claim (empty, or OCR/extraction fails) | System asks the user to resend a clear health claim. |

---

## 2. Appendix — Setup & Installation (README)

This appendix lets anyone reproduce and run the RapidTruth system.

### 2.1 Prerequisites
- **Docker Desktop** (for PostgreSQL, Redis, and the Evolution API WhatsApp gateway)
- **Python 3.10+** (for the FastAPI app and BERT training/inference)
- A spare **WhatsApp account/number** to connect as the bot

### 2.2 Start the infrastructure
```bash
docker compose up postgres redis evolution -d
```
Wait ~15 seconds for the services to become healthy.

### 2.3 Configure environment
```bash
cp .env.example .env
```
Key settings in `.env`:
```
EVOLUTION_API_URL=http://localhost:8080
DATABASE_URL=postgresql+asyncpg://rapidtruth:rapidtruth@localhost:5432/rapidtruth
BERT_MODEL_PATH=ml/model_m3        # the trained combined model (best)
FAISS_INDEX_PATH=data/faiss.index
VIRALITY_THRESHOLD=0.85
```

### 2.4 Install dependencies and run the app
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
Visit `http://localhost:8000/health` — it should return `{"status":"ok"}`.

### 2.5 Connect WhatsApp
1. Open `http://localhost:8080` (Evolution API).
2. Create an instance named `rapidtruth`.
3. Scan the QR code with the bot's WhatsApp.
4. Evolution API then forwards incoming messages to the FastAPI webhook automatically.

### 2.6 Build the dataset (PSM2)
```bash
python ml/scrape_sebenarnya.py        # 250 Malay hoaxes from Sebenarnya.my
python ml/build_experiment_data.py    # assembles data/dataset_full.csv (937 rows)
```

### 2.7 Train the models
```bash
# Reproduce the 3-model experiment (leak-free, class-weighted)
py -3.10 ml/experiment.py --models M1 M2 M3 --epochs 3

# Train the deployable models on full data
py -3.10 ml/train_production.py --models M1 M3 --epochs 3
```
Models are saved to `ml/model_m1` and `ml/model_m3`. Point `BERT_MODEL_PATH`
in `.env` at the one you want to deploy (`ml/model_m3` for the best model).

### 2.8 Project structure (key files)
```
app/                     FastAPI backend
  main.py                entry point + webhook
  services/
    classifier.py        BERT verdict + Truth Score
    rag.py               evidence retrieval from verified_facts
    media.py             OCR / PDF / URL parsing + cleaning
    whatsapp.py          Evolution API send/receive
ml/
  scrape_sebenarnya.py   collect Malaysian hoaxes (Sebenarnya.my API)
  verified_real.py       curated KKM/WHO true claims
  build_experiment_data.py   assemble tagged dataset
  experiment.py          3-model comparison (M1/M2/M3)
  train_production.py    train deployable M1 + M3 on full data
  langdetect.py          Malay/English tagging
data/
  dataset_full.csv       937-row tagged dataset
  sebenarnya.csv         scraped Malay hoaxes
results/
  comparison.csv         experiment results table
```
