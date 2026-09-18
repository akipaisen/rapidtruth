"""
Fine-tune a multilingual BERT model for health misinformation classification.

Usage:
    python ml/train.py                          # uses default data/health_misinfo.csv
    python ml/train.py --data path/to/data.csv  # custom dataset
    python ml/train.py --generate-seed          # create synthetic seed data first

Outputs trained model to ml/model_output/ — set BERT_MODEL_PATH=ml/model_output in .env.

Recommended runtime: GPU (Colab T4, local RTX, etc.)
For CPU-only, reduce --epochs to 1 and --batch-size to 4.
"""
import argparse
import os

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    get_linear_schedule_with_warmup,
)

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from ml.dataset import load_csv, generate_seed_csv

MODEL_NAME = "bert-base-multilingual-cased"
OUTPUT_DIR = "ml/model_output"
MAX_LEN = 256
ID2LABEL = {0: "FAKE", 1: "REAL"}
LABEL2ID = {"FAKE": 0, "REAL": 1}


class HealthMisinfoDataset(Dataset):
    def __init__(self, texts, labels, tokenizer):
        self.encodings = tokenizer(
            texts,
            truncation=True,
            padding=True,
            max_length=MAX_LEN,
            return_tensors="pt",
        )
        self.labels = torch.tensor(labels, dtype=torch.long)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        item = {k: v[idx] for k, v in self.encodings.items()}
        item["labels"] = self.labels[idx]
        return item


def train(data_path: str, epochs: int = 3, batch_size: int = 16, lr: float = 2e-5):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    texts, labels = load_csv(data_path)
    train_texts, val_texts, train_labels, val_labels = train_test_split(
        texts, labels, test_size=0.2, random_state=42, stratify=labels
    )

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=2,
        id2label=ID2LABEL,
        label2id=LABEL2ID,
    ).to(device)

    train_ds = HealthMisinfoDataset(train_texts, train_labels, tokenizer)
    val_ds = HealthMisinfoDataset(val_texts, val_labels, tokenizer)
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=batch_size)

    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
    total_steps = len(train_loader) * epochs
    scheduler = get_linear_schedule_with_warmup(
        optimizer, num_warmup_steps=total_steps // 10, num_training_steps=total_steps
    )

    print(f"Training on {len(train_texts)} samples, validating on {len(val_texts)}")

    for epoch in range(epochs):
        model.train()
        total_loss = 0
        for batch in train_loader:
            batch = {k: v.to(device) for k, v in batch.items()}
            outputs = model(**batch)
            loss = outputs.loss
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            scheduler.step()
            optimizer.zero_grad()
            total_loss += loss.item()

        avg_loss = total_loss / len(train_loader)

        # Validation
        model.eval()
        all_preds, all_labels = [], []
        with torch.no_grad():
            for batch in val_loader:
                batch = {k: v.to(device) for k, v in batch.items()}
                logits = model(**batch).logits
                preds = torch.argmax(logits, dim=-1).cpu().numpy()
                all_preds.extend(preds)
                all_labels.extend(batch["labels"].cpu().numpy())

        print(f"\nEpoch {epoch + 1}/{epochs} — loss: {avg_loss:.4f}")
        print(classification_report(all_labels, all_preds, target_names=["FAKE", "REAL"]))

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    model.save_pretrained(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"\nModel saved to {OUTPUT_DIR}")
    print("Set BERT_MODEL_PATH=ml/model_output in your .env file.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/health_misinfo.csv")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--lr", type=float, default=2e-5)
    parser.add_argument("--generate-seed", action="store_true",
                        help="Generate synthetic seed dataset before training")
    args = parser.parse_args()

    if args.generate_seed or not os.path.exists(args.data):
        print("Generating synthetic seed dataset...")
        generate_seed_csv(args.data)

    train(args.data, args.epochs, args.batch_size, args.lr)
