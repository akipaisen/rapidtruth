# RapidTruth

WhatsApp-native AI health misinformation fact-checker for Malaysia.

## Quick Start

### 1. Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- Python 3.11+ (for local dev / BERT training)

### 2. Start infrastructure (Evolution API + PostgreSQL)

```bash
docker compose up postgres evolution -d
```

Wait ~15 seconds for services to be healthy.

### 3. Run the FastAPI app locally

```bash
pip install -r requirements.txt
cp .env.example .env        # already done if you cloned this
uvicorn app.main:app --reload --port 8000
```

Visit http://localhost:8000/health — should return `{"status":"ok"}`.

### 4. Connect WhatsApp to Evolution API

Open http://localhost:8080 in your browser.  
Use API key `rapidtruth_evo_key` (set in docker-compose.yml).

1. POST to `http://localhost:8080/instance/create` to create an instance named `rapidtruth`
2. Scan the QR code with your WhatsApp
3. Evolution API will now forward messages to your FastAPI webhook automatically

### 5. Fine-tune BERT (Sprint 2 — needs GPU)

```bash
# Generate synthetic seed data and train
python ml/train.py --generate-seed --epochs 3

# Or train on your own CSV (text,label columns, label: 0=FAKE 1=REAL)
python ml/train.py --data data/health_misinfo.csv --epochs 5

# Test the trained model
python ml/predict.py "Vaksin COVID-19 mengandungi cip elektronik."
```

After training, update `.env`:
```
BERT_MODEL_PATH=ml/model_output
```

---

## Architecture

```
WhatsApp User
     │  forwards message
     ▼
Evolution API (port 8080)
     │  POST /webhook/message
     ▼
FastAPI (port 8000)
     ├─► BERT Classifier  → Truth Score (0–100%) + Label
     ├─► RAG (PostgreSQL) → Evidence justification
     └─► FAISS Index      → Virality check
     │
     ▼
WhatsApp reply to user
```

## Project Structure

```
app/
  main.py            FastAPI entry point
  config.py          Settings from .env
  routers/
    webhook.py       Evolution API webhook handler
  services/
    whatsapp.py      Send messages via Evolution API
    classifier.py    BERT Truth Score
    rag.py           PostgreSQL evidence retrieval
    virality.py      FAISS virality tracker
  models/
    schemas.py       Pydantic data models
ml/
  dataset.py         Dataset preparation
  train.py           BERT fine-tuning
  predict.py         CLI inference tool
db/
  init.sql           PostgreSQL schema + seed facts
data/                FAISS index + training CSV (gitignored)
```

## Model weights & data

The fine-tuned model weights (`ml/model_m1`, `ml/model_m3`, ~679 MB each) are **not tracked** in
git (they exceed GitHub's file-size limit). Regenerate them with:

```bash
python ml/build_experiment_data.py   # builds data/dataset_full.csv
python ml/experiment.py              # trains M1/M2/M3, writes results/
python ml/train_production.py        # trains deployable ml/model_m1 and ml/model_m3
```

- **Dataset:** `data/dataset_full.csv`, `data/sebenarnya.csv` (tagged by source, label, language)
- **Database dump / seed:** `db/init.sql`, `db/seed_facts.sql`, `db/seed_facts_2026.sql`
- **Secrets:** copy `.env.example` to `.env` and fill in your own WhatsApp Cloud API credentials.
