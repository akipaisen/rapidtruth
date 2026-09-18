"""
Standalone inference script — useful for testing the model from the command line.

Usage:
    python ml/predict.py "Minum air lemon setiap pagi boleh sembuhkan kanser."
    python ml/predict.py --file data/test_messages.txt
"""
import argparse
import sys
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_PATH = "ml/model_output"
ID2LABEL = {0: "FAKE", 1: "REAL"}


def predict_single(text: str, tokenizer, model, device) -> dict:
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=256,
        padding=True,
    )
    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():
        logits = model(**inputs).logits
        probs = torch.softmax(logits, dim=-1)[0]

    fake_prob = probs[0].item()
    real_prob = probs[1].item()
    label = ID2LABEL[int(torch.argmax(probs).item())]
    score = (real_prob if label == "REAL" else fake_prob) * 100

    return {"text": text[:80], "label": label, "score": round(score, 1),
            "real_prob": round(real_prob, 4), "fake_prob": round(fake_prob, 4)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("text", nargs="?", help="Message text to classify")
    parser.add_argument("--file", help="File with one message per line")
    parser.add_argument("--model", default=MODEL_PATH)
    args = parser.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForSequenceClassification.from_pretrained(args.model).to(device)
    model.eval()

    messages = []
    if args.text:
        messages = [args.text]
    elif args.file:
        with open(args.file, encoding="utf-8") as f:
            messages = [line.strip() for line in f if line.strip()]
    else:
        print("Enter messages (Ctrl+D / Ctrl+Z to quit):")
        messages = [line.strip() for line in sys.stdin if line.strip()]

    for msg in messages:
        result = predict_single(msg, tokenizer, model, device)
        print(f"[{result['label']}] {result['score']:.0f}% — {result['text']}")


if __name__ == "__main__":
    main()
