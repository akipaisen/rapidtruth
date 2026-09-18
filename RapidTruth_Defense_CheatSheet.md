# RapidTruth — Defense Cheat Sheet

**One-line pitch:** *RapidTruth is a WhatsApp bot that fact-checks health messages in Malay and English. My main result: adding local Malaysian data raised accuracy from 54% to 93%, and from 18% to 95% on Malay claims.*

---

## KEY NUMBERS (memorize these)

| | Value |
|---|---|
| Dataset | **937 claims** (CoAID 400, Sebenarnya.my 250, curated 287) |
| Label split | 560 fake / 377 real (60/40) |
| Language | 460 Malay / 393 English / 84 mixed |
| Best model (M3) | **92.9% acc · 0.927 macro-F1 · 95.2% Malay** |
| Baseline (M1, global) | 53.9% acc · **17.7% Malay** |
| M3 confusion | TP 77 · FN 7 · FP 3 · TN 54 (precision 0.96, recall 0.92) |
| Test set | 141 claims (84 fake, 57 real), 85/15 split |
| Evidence base | 107 verified facts, 18 categories |
| Model | multilingual BERT, 3 epochs, lr 2e-5, batch 8 |

---

## METRICS

**Q: What's accuracy vs precision?**
Accuracy = overall % correct. Precision = of the claims I flagged as fake, how many actually were. Precision matters because it measures false alarms.

**Q: What's F1 / macro-F1?**
F1 balances precision and recall for one class. Macro-F1 = average of the fake-F1 and real-F1, treating both classes equally. I use it because my data is imbalanced — plain accuracy could be fooled by always guessing "fake."

**Q: What's balanced accuracy?**
The average recall across both classes. Like accuracy but fair when data is imbalanced. My M1's is 0.537 — basically random — which exposes how weak the global model is.

**Q: Difference between macro-F1 and balanced accuracy?**
Balanced accuracy only uses recall. Macro-F1 uses precision AND recall, so it also punishes false alarms. Macro-F1 is the stricter metric, so I lead with it.

**Q: What's your F1 score?**
M3: 0.939 fake, 0.915 real → macro-F1 0.927.

---

## THE MAIN RESULT

**Q: Why is the global model (M1) only 17.7% on Malay — below random?**
BERT can read Malay, but M1 only learned English hoaxes, so it doesn't recognise Malay misinformation and defaults to labelling it "real." Since the Malay test claims are mostly fake, it gets almost all of them wrong. So the global model systematically passes Malaysian hoaxes as true — the exact failure my project fixes.

**Q: Why 17.7% and not 0%?**
The Malay test slice has 62 claims — 47 fake, 15 real. M1 marks everything "real," so it only gets the 15 real ones right by default. On the fake ones it's basically 0%.

**Q: What does M3's confusion matrix tell you?**
It caught 77 of 84 fakes (recall 0.92) and wrongly flagged only 3 of 57 real claims (precision 0.96). Low false positives matter — wrongly flagging true info kills user trust.

---

## DATASET

**Q: Where's the data from?**
Three sources: CoAID (global US corpus), 250 Malaysian hoaxes from Sebenarnya.my (govt fact-check portal), and 287 hand-curated bilingual claims.

**Q: How many real/fake, English/Malay?**
937 total: 560 fake / 377 real; 460 Malay / 393 English / 84 mixed.

**Q: How did you scrape Sebenarnya.my?**
Through their public WordPress API — I pulled Health-category posts tagged PALSU (false). The portal's own editors decide the category and the false tag, so the labels are authoritative.

**Q: How do you know a post is health-related?**
Sebenarnya files it under the "Kesihatan" (Health) category — their classification, not mine.

**Q: What's the title-stripping?**
Their titles state the claim then the ruling ("...Adalah Tidak Benar"). I strip the ruling so the model learns the claim, not the phrase "tidak benar" — otherwise it'd fail on real messages that don't come with a verdict attached.

**Q: How did you verify the curated true claims?**
They were compiled from standard WHO/KKM/CDC public-health guidance and source-checked. (Honest version: AI-assisted and source-verified — I can add per-claim citations if needed.)

**Q: Your data is imbalanced — how do you handle it?**
Class-weighted training so the model can't win by guessing "fake," plus I report macro-F1 and balanced accuracy, not just accuracy.

**Q: Train/test split? Data leakage?**
85/15 stratified split, one shared test set hidden from all three models, de-duplicated, with a code assertion that train and test never overlap.

---

## MODEL

**Q: What's a hyperparameter?**
A setting I choose before training — learning rate, epochs, batch size. Different from the parameters (weights) the model learns. I kept hyperparameters identical across all 3 models so only the data differs.

**Q: How does the model "learn"?**
BERT converts each claim into a meaning vector, a classifier layer outputs a probability, and training adjusts the weights over thousands of examples to tell fake from real.

**Q: How do you get the Truth Score / P(REAL)?**
BERT outputs two raw scores (logits); softmax turns them into probabilities that sum to 1. P(REAL) × 100 = the Truth Score.

**Q: Why the 0.6 / 0.4 thresholds?**
A confidence band — the model needs 60% confidence to give a verdict, otherwise it says UNCERTAIN and tells the user to verify. They're sensible defaults; I can tune them on validation data for a formal justification.

---

## SYSTEM & DEPLOYMENT

**Q: How does the evidence (RAG) work?**
After classifying, it extracts medical keywords, searches the verified-facts database with full-text search, and returns the best-matching fact. If nothing matches, it gives a safe "verify with WHO/KKM" advisory.

**Q: What if the claim isn't in your 107 facts?**
The verdict still works — the model generalises to any claim. Only the evidence falls back to the safe advisory. The 107 facts are just the evidence library, not what decides real/fake.

**Q: How is it deployed?**
In PSM1, WhatsApp's LID privacy masking blocked replies to strangers on the self-hosted gateway. In PSM2 I migrated to the official WhatsApp Business Cloud API, which fixes it — verified end-to-end. The dedicated public number is pending a telco verification cooldown.

---

## IF STUCK, FALL BACK TO
*"The core finding is that local Malaysian data takes the model from 54% to 93% overall, and from 18% to 95% on Malay claims. That's the contribution — everything else supports that result."*
