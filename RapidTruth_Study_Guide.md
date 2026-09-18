# RapidTruth — Presentation Study Guide

---

## SLIDE 1 — Title
**Say:** "RapidTruth — an AI-powered WhatsApp fact-checker for health misinformation in Malaysia."
**Know:** Your name, SV name (Dr. Sazalinsyah Bin Razali), Faculty of AI and Cyber Security, UTeM.

---

## SLIDE 2 — The Problem
1. **Viral & fast** — health hoaxes spread on WhatsApp faster than manual fact-checkers respond.
2. **Bilingual nuance** — global detectors miss Malay / "Bahasa Rojak" health claims.
3. **Friction to verify** — existing tools need users to leave WhatsApp and search a website.

**Likely Q: "Why WhatsApp specifically?"**
> WhatsApp is Malaysia's dominant messaging platform and the primary vector for health misinformation spread — meeting users where the problem actually happens removes friction to verify.

---

## SLIDE 3 — Objectives (know these word-for-word, they map to your evaluation)
1. Design a multilingual **BERT** NLP pipeline for bilingual (EN+MS) classification → Truth Score + verdict.
2. Implement a **WhatsApp chatbot** via Evolution API — verify without leaving the app.
3. Integrate a verified medical knowledge base (**RAG**) + multimodal inputs (text/image/PDF/URL).
4. **Evaluate** the system's ability to distinguish deceptive vs authentic health claims.

**Likely Q: "Did you meet all objectives?"**
> Yes — all four demonstrated: BERT pipeline built and evaluated (~95% accuracy), WhatsApp bot deployed and tested live, RAG+multimodal implemented, and functional/AI evaluation completed (Ch5).

---

## SLIDE 4 — Existing Systems Comparison
| Capability | Sebenarnya.my | AIFA | BeritaDebunked | MyCheck | **RapidTruth** |
|---|---|---|---|---|---|
| WhatsApp-native | No | Yes | No | No | **Yes** |
| Health-domain focus | No | No | No | No | **Yes** |
| Bilingual NLP | Partial | Partial | No | No | **Yes** |
| Truth Score | No | No | No | No | **Yes** |
| Virality tracking | No | No | No | No | **Yes** |
| Automated 24/7 | Manual | Partial | Partial | Manual | **Yes** |

**Know each system:**
- **Sebenarnya.my** — MCMC govt portal, launched 2017, manual search, 70M+ views.
- **AIFA** — the WhatsApp/web chatbot ON Sebenarnya.my (launched Jan 2025), general fact-check, not health-specific.
- **BeritaDebunked** — research-grade browser extension, strong technical accuracy but limited real-world adoption (not WhatsApp).
- **MyCheck Malaysia** — Bernama's editorially-independent portal (since March 2020), human-only, no AI/automation.

**Likely Q: "Isn't AIFA basically the same as you?"**
> AIFA is general-purpose fact-checking (any topic), not health-domain specialised, doesn't give a quantitative Truth Score, and has no virality tracking or RAG-based evidence — RapidTruth is purpose-built for the health domain with those specific capabilities.

---

## SLIDE 5 — Methodology
**Agile**, chosen over Waterfall because integrating multiple AI components (BERT, RAG, FAISS) needs iterative refinement.
**5 phases (looped):** Planning → Requirement Analysis → Design → Implementation → Testing & Evaluation.
**PSM 1** = Planning through Design. **PSM 2** = 4 implementation sprints + testing.

**Likely Q: "Why Agile over Waterfall?"**
> AI model fine-tuning is exploratory — you don't know optimal hyperparameters/dataset composition upfront. Agile's short sprints let you test and refine continuously rather than committing to a rigid upfront design.

---

## SLIDE 6 — System Architecture (3 layers — know this cold)
1. **Input Layer** — WhatsApp User ↔ Evolution API Gateway
2. **Processing Layer** (FastAPI backend, async) — orchestrates:
   - Input Processing (OCR/PyMuPDF/trafilatura)
   - BERT Classifier (Truth Score + verdict)
   - RAG Evidence Retrieval ↔ PostgreSQL Verified Facts
   - FAISS Virality Tracker
3. **Output Layer** — Reply Formatter → verdict, Truth Score, evidence, virality alert

**Likely Q: "Why FastAPI?"**
> Asynchronous by design — can handle concurrent WhatsApp messages without blocking, which matters because BERT inference, RAG DB queries, and FAISS lookups all run per message.

---

## SLIDE 7 — Process Flow
Receive (text/image/PDF/URL) → Classify (BERT) → Retrieve (RAG) → Alert (FAISS) → Reply.
**Know:** duplicate-webhook detection (Evolution fires events twice — dedup cache prevents double replies).

---

## SLIDE 8 — The AI Core (3 components — this is your technical heart, know deeply)

### BERT Classifier
- Base model: **bert-base-multilingual-cased** (Devlin et al., 2019), fine-tuned.
- Output: 2-class logits (FAKE/REAL) → softmax → probabilities.
- **Truth Score = P(REAL) × 100** — always. So FAKE verdict = low score, REAL = high score (no contradiction).
- Verdict: REAL if P(REAL)≥0.6, FAKE if P(FAKE)≥0.6, else UNCERTAIN.
- Trained on: CoAID (COVID misinformation dataset, Cui & Lee 2020) + curated Malay/English claims + "soft misinformation" examples (claims phrased as advice, e.g. "reduces cancer risk by 90%").

### RAG (Retrieval-Augmented Generation)
- Lewis et al. (2020) architecture — grounds output in retrieved facts instead of generating from scratch (avoids hallucination).
- Implementation: extract medical keywords from claim → PostgreSQL full-text search (must have actual match, no fallback-to-random) → ILIKE keyword fallback → neutral advisory if nothing matches.
- **120 verified facts**, 19+ categories (heart, diabetes, cancer, nutrition, medication, infectious disease, mental health, medical devices, etc.), bilingual.

### FAISS (Facebook AI Similarity Search)
- Johnson, Douze & Jégou (2019).
- Each message embedded via **paraphrase-multilingual-MiniLM-L12-v2** (384-dim sentence-transformer).
- Cosine similarity vs stored embeddings; threshold **0.85** → flagged viral.
- Catches reworded/paraphrased repeats, not just exact duplicates.

**Likely Q: "Why not just use an LLM like GPT/Llama for everything?"**
> Classification is a narrower task than generation — an encoder model like BERT is architecturally suited to it, runs on CPU (no GPU cost), and is fine-tunable on a small domain-specific dataset. An LLM would be slower, costlier, and prone to hallucinating "evidence" — which is exactly what RAG is designed to prevent by grounding answers in a real database.

**Likely Q: "How does RAG avoid giving irrelevant evidence?"**
> It extracts medical keywords from the claim first (not the raw text) and requires the full-text search to find an actual match — if nothing genuinely matches, it returns a neutral advisory rather than a random unrelated fact. (This was a real bug I found and fixed — be ready to mention if asked about the process.)

---

## SLIDE 9 — Results
- **~95% accuracy** (conservative reporting figure across training runs).
- FAKE: Precision 0.98, Recall 0.94, F1 0.96 (nearly no false negatives on fake claims — high precision means it rarely wrongly calls something fake).
- REAL: Precision 0.95, Recall 0.98, F1 0.96.
- **8/8 functional test cases passed** (text, image, PDF, URL, non-health, duplicate, virality, all 4 input types).

**Likely Q: "Is 95% good enough? What about false negatives?"**
> High precision on FAKE (0.98) means when it says FAKE, it's very likely correct — important because false accusations of "fake" undermine trust. Recall of 0.94 means it still catches the vast majority. No system is perfect; that's why evidence + Truth Score are shown, not a binary block.

**Likely Q: "What's your validation methodology?"**
> Held-out validation split of a balanced, curated dataset combining CoAID and hand-labelled bilingual health claims — evaluated with standard precision/recall/F1 per class plus accuracy.

⚠️ **Be honest if pressed further:** the validation set is relatively small (~100+ samples) and drawn from similar distribution to training data — not an independent large-scale benchmark. If asked directly about robustness, acknowledge: the model is strong on clean claim text but more sensitive to noisy/social-media-formatted input — named explicitly as a limitation and future work.

---

## SLIDE 10 — Live Demo
- Shows a mock REAL reply card format: Verdict, Truth Score, Evidence, Source (if URL), Virality Alert, sign-off "Tidak Pasti Jangan Kongsi."
- Point to PRJ-6 video for the full walkthrough.

**During live demo (if doing one):** ONLY use your pre-verified messages (see script). Do not improvise new claims.

---

## SLIDE 11 — Deployment: Two-Stage Approach (KEY SLIDE — rehearse this out loud)
- **PSM 1:** Deployed & tested on Evolution API gateway, dedicated number. Full pipeline confirmed working on live WhatsApp traffic.
- **The Hiccup:** WhatsApp's **Linked Identifier (LID)** privacy system masks senders' real phone numbers. The unofficial Evolution gateway cannot deliver replies to LID-masked senders. **This is a gateway limitation, not a flaw in the RapidTruth pipeline** — classification, RAG, and FAISS all worked correctly; only the reply delivery failed for masked senders.
- **PSM 2:** Migrate to the **official WhatsApp Business Cloud API** (Meta). Delivers verified real sender numbers, removing the LID limitation. Only the messaging layer changes — BERT/RAG/FAISS carry over unchanged.

**Say this line clearly if asked:** *"a gateway limitation, not a pipeline flaw."*

**Likely Q: "Why didn't you just use the Cloud API from the start?"**
> The Cloud API requires Meta Business verification (can take days) and a dedicated number not registered on a regular WhatsApp app — it's a production-grade path best pursued once the core system is validated, which is exactly what PSM 1 achieved with the gateway approach.

**Likely Q: "What is LID exactly?"**
> WhatsApp's Linked Identifier — a newer privacy-addressing scheme where WhatsApp presents an opaque ID instead of the sender's real phone number to third-party integrations, to protect user privacy. It affects unofficial/multi-device API gateways like Evolution but not official Meta-provided APIs.

---

## SLIDE 12 — Limitations & Improvements
1. Training data still leans toward COVID-19 (from CoAID base).
2. Keyword-based RAG retrieval — could upgrade to semantic (pgvector) search for paraphrased claims.
3. Expand Malay dataset; add Mandarin/Tamil.
4. Add admin dashboard for monitoring/fact updates.

(Also acceptable to mention if pressed: sensitivity to noisy/branded OCR input; small validation set.)

---

## SLIDE 13 — Conclusion
All objectives met. 95% accuracy, bilingual, multimodal, evidence-based. Public deployment path = Cloud API in PSM2.

## SLIDE 14 — Thank You / Q&A

---

# 🎯 TOP LIKELY CROSS-CUTTING QUESTIONS

**"What's your main contribution?"**
> A WhatsApp-native, health-domain-specific, bilingual fact-checker combining classification (BERT), grounded evidence (RAG), and virality detection (FAISS) — no existing Malaysian platform combines all of these.

**"What would you do differently / what's next?"**
> Larger and more diverse training data (a proper claim-verdict dataset like PubHealth, not FakeHealth — its labels reflect journalism quality, not claim truth, which I actually discovered causes accuracy to collapse if used naively), semantic RAG retrieval, and the Cloud API migration.

**"How is your Truth Score different from just a probability?"**
> It's the same underlying probability (P(REAL)) but redefined so that low score always means "more likely fake" and high always means "more likely real" — consistent no matter the verdict, avoiding the earlier bug where a FAKE verdict could confusingly show a high score.

**"What happens with ambiguous/borderline claims?"**
> UNCERTAIN verdict — when neither class crosses the 0.6 confidence threshold — rather than forcing a possibly-wrong binary decision.

**"How did you evaluate the RAG component specifically?"**
> Functional testing confirmed it retrieves relevant facts for in-domain queries and returns a neutral advisory (not a random fact) when no genuine match exists — this correctness constraint was specifically engineered after identifying that naive similarity fallback could surface irrelevant evidence.

**"Data privacy / ethics?"**
> Only processes message content needed for classification; verified facts come from authoritative sources (WHO, KKM, CDC); no PII is stored beyond what's needed for audit logging (message_log table).

---

# 🔑 Numbers to have memorized
- **~95%** accuracy (say "approximately")
- **590–618** training samples (bilingual, balanced)
- **120** verified facts, **19+** categories
- **0.85** FAISS similarity threshold
- **0.6** classification confidence threshold
- **384-dim** sentence embeddings (MiniLM-L12-v2)
- **8/8** functional tests passed
- Bert-base-**multilingual**-cased (104 languages, incl. Malay+English)

---

# ⚠️ If your model misbehaves live
Stay calm — say: *"This demonstrates a known limitation I documented — the model is more sensitive to unusual phrasing or formatting; that's explicitly named in my limitations and future work."* Then move to a pre-verified message. Turning a live glitch into a demonstrated awareness of your own system's limits is a strong answer, not a failure.
