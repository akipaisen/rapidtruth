"""
BERT-based health misinformation classifier.

Initially loads a multilingual BERT model from HuggingFace.
After fine-tuning (run ml/train.py), point BERT_MODEL_PATH in .env to
your saved checkpoint and it will load that instead.
"""
import os
import logging
from pathlib import Path

from app.config import settings

logger = logging.getLogger(__name__)

# Label mapping from fine-tuning (0 = FAKE, 1 = REAL)
ID2LABEL = {0: "FAKE", 1: "REAL"}


class BERTClassifier:
    def __init__(self):
        self._tokenizer = None
        self._model = None

    def _load(self):
        import torch
        from transformers import AutoTokenizer, AutoModelForSequenceClassification

        model_path = settings.bert_model_path
        if Path(model_path).exists():
            logger.info("Loading fine-tuned BERT from %s", model_path)
            source = model_path
        else:
            logger.warning(
                "Fine-tuned model not found at %s — loading base model %s",
                model_path, settings.bert_base_model,
            )
            source = settings.bert_base_model

        try:
            self._tokenizer = AutoTokenizer.from_pretrained(source)
            self._model = AutoModelForSequenceClassification.from_pretrained(
                source,
                num_labels=2,
                ignore_mismatched_sizes=True,
            )
            self._model.eval()
        except Exception as e:
            logger.error("Failed to load BERT model: %s — will return UNCERTAIN", e)
            self._model = None
            self._tokenizer = None
            raise

    def predict(self, text: str) -> tuple[float, str]:
        """Return (truth_score 0–100, label 'REAL'|'FAKE'|'UNCERTAIN')."""
        try:
            import torch
        except ModuleNotFoundError:
            logger.warning("torch not installed — returning placeholder score")
            return 50.0, "UNCERTAIN"

        if self._model is None:
            try:
                self._load()
            except Exception:
                return 50.0, "UNCERTAIN"

        inputs = self._tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True,
        )
        with torch.no_grad():
            logits = self._model(**inputs).logits
            probs = torch.softmax(logits, dim=-1)[0]

        fake_prob = probs[0].item()
        real_prob = probs[1].item()

        # Truth Score always represents P(REAL) — higher = more likely genuine
        truth_score = real_prob * 100

        if real_prob >= 0.6:
            label = "REAL"
        elif fake_prob >= 0.6:
            label = "FAKE"
        else:
            label = "UNCERTAIN"

        return round(truth_score, 1), label


classifier = BERTClassifier()
