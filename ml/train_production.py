# -*- coding: utf-8 -*-
"""Train the DEPLOYABLE models on the FULL dataset (no hold-out).

The experiment (ml/experiment.py) held out a test set to compare M1/M2/M3
fairly. For deployment and the user study we want models trained on ALL of
their data. This produces two saved models:

    ml/model_m1  — CoAID only          (the "global baseline" for the A/B study)
    ml/model_m3  — CoAID + local (all) (the improved model → live bot)

Point the app at the one you want:  BERT_MODEL_PATH=ml/model_m3

Run:  py -3.10 ml/train_production.py
      py -3.10 ml/train_production.py --models M3     # just the production model
"""
import argparse
import csv
import os
import sys
import pathlib
from collections import Counter

import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, AutoModelForSequenceClassification,
    get_linear_schedule_with_warmup,
)

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))

DATA = "data/dataset_full.csv"
MODEL_NAME = "bert-base-multilingual-cased"
MAX_LEN = 256
SEED = 42
ID2LABEL = {0: "FAKE", 1: "REAL"}
LABEL2ID = {"FAKE": 0, "REAL": 1}

SOURCES = {
    "M1": {"coaid"},
    "M3": {"coaid", "manual", "sebenarnya"},
}
OUTDIR = {"M1": "ml/model_m1", "M3": "ml/model_m3"}


class DS(Dataset):
    def __init__(self, texts, labels, tok):
        self.enc = tok(texts, truncation=True, padding=True,
                       max_length=MAX_LEN, return_tensors="pt")
        self.labels = torch.tensor(labels, dtype=torch.long)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        d = {k: v[i] for k, v in self.enc.items()}
        d["labels"] = self.labels[i]
        return d


def load(sources):
    texts, labels = [], []
    with open(DATA, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["source"] in sources:
                texts.append(r["text"])
                labels.append(int(r["label"]))
    return texts, labels


def train(name, epochs, batch, lr, device):
    texts, labels = load(SOURCES[name])
    lc = Counter(labels)
    print(f"\n=== {name} ===  training on ALL {len(texts)} rows  "
          f"(FAKE={lc[0]} REAL={lc[1]}) -> {OUTDIR[name]}")

    tok = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME, num_labels=2, id2label=ID2LABEL, label2id=LABEL2ID).to(device)

    n = len(labels)
    w = torch.tensor([n / (2 * lc[0]), n / (2 * lc[1])], dtype=torch.float).to(device)
    loss_fn = torch.nn.CrossEntropyLoss(weight=w)

    dl = DataLoader(DS(texts, labels, tok), batch_size=batch, shuffle=True)
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
    total = len(dl) * epochs
    sched = get_linear_schedule_with_warmup(opt, total // 10, total)

    for ep in range(epochs):
        model.train()
        tot = 0.0
        for b in dl:
            y = b.pop("labels").to(device)
            b = {k: v.to(device) for k, v in b.items()}
            loss = loss_fn(model(**b).logits, y)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step(); sched.step(); opt.zero_grad()
            tot += loss.item()
        print(f"  {name} epoch {ep+1}/{epochs}  loss={tot/len(dl):.4f}")

    os.makedirs(OUTDIR[name], exist_ok=True)
    model.save_pretrained(OUTDIR[name])
    tok.save_pretrained(OUTDIR[name])
    print(f"  {name} saved -> {OUTDIR[name]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["M1", "M3"])
    ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--lr", type=float, default=2e-5)
    args = ap.parse_args()

    torch.manual_seed(SEED); np.random.seed(SEED)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}  |  models: {args.models}")
    for m in args.models:
        train(m, args.epochs, args.batch_size, args.lr, device)
    print("\nDone. Set BERT_MODEL_PATH=ml/model_m3 in .env to deploy the best model.")


if __name__ == "__main__":
    main()
