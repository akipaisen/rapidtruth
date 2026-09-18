# -*- coding: utf-8 -*-
"""PSM2 three-model experiment: does local Malaysian data improve the classifier?

Models (differ only in TRAINING data; identical architecture & hyperparameters):
    M1  CoAID only          (US/global, COVID-heavy, English)
    M2  manual + sebenarnya (hand-curated + Malaysian govt hoaxes, Malay-rich)
    M3  CoAID + local mix    (everything)

Fair comparison design:
    * One shared, stratified GLOBAL TEST SET is carved out first (by label x source)
      and hidden from ALL three models. Every model is evaluated on this same set,
      so differences are due to training data, not different test sets.
    * NO DATA LEAKAGE: the dataset is de-duplicated on normalised text, and test
      rows are removed from every training set by identity. We assert that the
      normalised-text keys of train and test are disjoint for each model.
    * Class-weighted cross-entropy handles label imbalance (M2 is FAKE-heavy).

Metrics (FAKE = positive class, id 0):
    confusion matrix, precision/recall/F1 per class, macro-F1, balanced accuracy,
    plus accuracy on the LOCAL (Malay/Malaysian) slice of the test set.

Run (CPU is fine, ~15 min/model):
    py -3.10 ml/experiment.py                 # full run, all three models
    py -3.10 ml/experiment.py --smoke         # fast plumbing check (tiny, 1 epoch)
    py -3.10 ml/experiment.py --models M1 M3  # subset
"""
import argparse
import csv
import json
import os
import sys
import pathlib
from collections import Counter

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix, precision_recall_fscore_support,
    balanced_accuracy_score, accuracy_score,
)
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, AutoModelForSequenceClassification,
    get_linear_schedule_with_warmup,
)

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))

DATA = "data/dataset_full.csv"
RESULTS_DIR = "results"
MODEL_NAME = "bert-base-multilingual-cased"
MAX_LEN = 256
SEED = 42
POS = 0  # FAKE is the positive class

MODEL_SOURCES = {
    "M1": {"coaid"},
    "M2": {"manual", "sebenarnya"},
    "M3": {"coaid", "manual", "sebenarnya"},
}


def norm(t):
    return " ".join(t.lower().split())


def load_rows():
    with open(DATA, encoding="utf-8") as f:
        return list(csv.DictReader(f))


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


def make_global_test(rows, test_frac=0.15, smoke=False):
    """Stratified hold-out by (label, source). Returns (train_pool, test_rows)."""
    strata = {}
    for r in rows:
        strata.setdefault((r["label"], r["source"]), []).append(r)
    rng = np.random.default_rng(SEED)
    test = []
    for key, group in strata.items():
        idx = np.arange(len(group))
        rng.shuffle(idx)
        k = max(1, int(round(len(group) * test_frac)))
        test += [group[i] for i in idx[:k]]
    test_keys = {norm(r["text"]) for r in test}
    train_pool = [r for r in rows if norm(r["text"]) not in test_keys]
    if smoke:  # shrink everything for a fast plumbing check (keep both labels)
        fake = [r for r in test if r["label"] == "0"][:15]
        real = [r for r in test if r["label"] == "1"][:15]
        test = fake + real
        test_keys = {norm(r["text"]) for r in test}
        train_pool = train_pool[:120]
    return train_pool, test, test_keys


def train_one(name, train_rows, test_rows, test_keys, epochs, batch, lr, device, smoke):
    src = MODEL_SOURCES[name]
    tr = [r for r in train_rows if r["source"] in src]
    if smoke:
        tr = tr[:60]

    # ---- leakage assertion ----
    tr_keys = {norm(r["text"]) for r in tr}
    leaked = tr_keys & test_keys
    assert not leaked, f"{name}: {len(leaked)} leaked rows between train and test!"

    tr_texts = [r["text"] for r in tr]
    tr_labels = [int(r["label"]) for r in tr]
    lab_count = Counter(tr_labels)
    print(f"\n=== {name} ===  train={len(tr)}  FAKE={lab_count[0]} REAL={lab_count[1]}  "
          f"(leak-check OK, {len(test_rows)} shared test rows)")

    tok = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME, num_labels=2,
        id2label={0: "FAKE", 1: "REAL"}, label2id={"FAKE": 0, "REAL": 1},
    ).to(device)

    # class weights = inverse frequency (handles M2's FAKE skew)
    n = len(tr_labels)
    w = torch.tensor([n / (2 * lab_count[0]), n / (2 * lab_count[1])],
                     dtype=torch.float).to(device)
    loss_fn = torch.nn.CrossEntropyLoss(weight=w)

    dl = DataLoader(DS(tr_texts, tr_labels, tok), batch_size=batch, shuffle=True)
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
    total = len(dl) * epochs
    sched = get_linear_schedule_with_warmup(opt, total // 10, total)

    for ep in range(epochs):
        model.train()
        tot = 0.0
        for b in dl:
            labels = b.pop("labels").to(device)
            b = {k: v.to(device) for k, v in b.items()}
            logits = model(**b).logits
            loss = loss_fn(logits, labels)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step(); sched.step(); opt.zero_grad()
            tot += loss.item()
        print(f"  {name} epoch {ep+1}/{epochs}  loss={tot/len(dl):.4f}")

    return evaluate(name, model, tok, test_rows, device, batch)


def evaluate(name, model, tok, test_rows, device, batch):
    model.eval()
    texts = [r["text"] for r in test_rows]
    y = [int(r["label"]) for r in test_rows]
    is_local = [r["source"] in ("manual", "sebenarnya") and r["lang"] == "ms"
                for r in test_rows]
    preds = []
    with torch.no_grad():
        for i in range(0, len(texts), batch):
            enc = tok(texts[i:i+batch], truncation=True, padding=True,
                      max_length=MAX_LEN, return_tensors="pt").to(device)
            preds += torch.argmax(model(**enc).logits, dim=-1).cpu().tolist()

    cm = confusion_matrix(y, preds, labels=[0, 1])  # rows true [FAKE,REAL]
    tn_real, fp, fn, tp = None, None, None, None
    # with POS=FAKE=0: TP=fake->fake, FN=fake->real, FP=real->fake, TN=real->real
    tp = int(cm[0, 0]); fn = int(cm[0, 1]); fp = int(cm[1, 0]); tn = int(cm[1, 1])
    p, r, f1, _ = precision_recall_fscore_support(
        y, preds, labels=[0, 1], zero_division=0)
    macro_f1 = float(np.mean(f1))
    bal_acc = float(balanced_accuracy_score(y, preds))
    acc = float(accuracy_score(y, preds))

    # local-slice accuracy
    loc_y = [yy for yy, l in zip(y, is_local) if l]
    loc_p = [pp for pp, l in zip(preds, is_local) if l]
    loc_acc = float(accuracy_score(loc_y, loc_p)) if loc_y else None

    res = {
        "model": name,
        "confusion_matrix": {"TP_fake": tp, "FN": fn, "FP": fp, "TN_real": tn},
        "precision": {"FAKE": float(p[0]), "REAL": float(p[1])},
        "recall": {"FAKE": float(r[0]), "REAL": float(r[1])},
        "f1": {"FAKE": float(f1[0]), "REAL": float(f1[1])},
        "macro_f1": macro_f1,
        "balanced_accuracy": bal_acc,
        "accuracy": acc,
        "local_ms_accuracy": loc_acc,
        "local_ms_n": len(loc_y),
    }
    print(f"  {name} RESULTS  acc={acc:.3f}  macroF1={macro_f1:.3f}  "
          f"balAcc={bal_acc:.3f}  localMS_acc={loc_acc}  "
          f"[TP={tp} FN={fn} FP={fp} TN={tn}]")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["M1", "M2", "M3"])
    ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--batch-size", type=int, default=8)
    ap.add_argument("--lr", type=float, default=2e-5)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    if args.smoke:
        args.epochs = 1

    torch.manual_seed(SEED); np.random.seed(SEED)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}  |  models: {args.models}  |  epochs: {args.epochs}"
          f"{'  [SMOKE]' if args.smoke else ''}")

    rows = load_rows()
    train_pool, test_rows, test_keys = make_global_test(rows, smoke=args.smoke)
    tc = Counter(r["label"] for r in test_rows)
    print(f"Shared global test set: {len(test_rows)} rows (FAKE={tc['0']} REAL={tc['1']})")

    os.makedirs(RESULTS_DIR, exist_ok=True)
    results = []
    for m in args.models:
        results.append(train_one(m, train_pool, test_rows, test_keys,
                                 args.epochs, args.batch_size, args.lr, device, args.smoke))

    out = os.path.join(RESULTS_DIR, "experiment_results.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    # comparison table
    csv_out = os.path.join(RESULTS_DIR, "comparison.csv")
    with open(csv_out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "accuracy", "macro_f1", "balanced_accuracy",
                    "local_ms_accuracy", "TP", "FN", "FP", "TN"])
        for r in results:
            c = r["confusion_matrix"]
            w.writerow([r["model"], f"{r['accuracy']:.3f}", f"{r['macro_f1']:.3f}",
                        f"{r['balanced_accuracy']:.3f}",
                        f"{r['local_ms_accuracy']:.3f}" if r['local_ms_accuracy'] is not None else "NA",
                        c["TP_fake"], c["FN"], c["FP"], c["TN_real"]])
    print(f"\nSaved -> {out}  and  {csv_out}")
    print("\n" + "=" * 60)
    print(f"{'MODEL':6}{'ACC':>8}{'MACRO-F1':>10}{'BAL-ACC':>9}{'LOCAL-MS':>10}")
    for r in results:
        lm = f"{r['local_ms_accuracy']:.3f}" if r['local_ms_accuracy'] is not None else "NA"
        print(f"{r['model']:6}{r['accuracy']:>8.3f}{r['macro_f1']:>10.3f}"
              f"{r['balanced_accuracy']:>9.3f}{lm:>10}")


if __name__ == "__main__":
    main()
