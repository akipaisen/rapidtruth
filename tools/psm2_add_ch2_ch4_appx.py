# -*- coding: utf-8 -*-
"""Add PSM2 content to the report copy:
  - Chapter 2 (Methodology): dataset construction + 3-model design (before REQUIREMENT ANALYSIS)
  - Chapter 4 (Design): message-handling flow + use-case table (before RESULTS AND DISCUSSION)
  - Appendices: setup guide, questionnaire, dataset sample (after APPENDICES)
"""
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
IMG = r"C:\Users\Admin\Documents\RapidTruth\diagrams\fig_usage_flow.png"
doc = docx.Document(PATH)


def find_h1(keyword):
    for p in doc.paragraphs:
        if p.style.name == "Heading 1" and keyword in p.text.upper():
            return p
    raise SystemExit(f"heading '{keyword}' not found")


def para_before(ref, text, style="Body Text"):
    return ref.insert_paragraph_before(text, style=style)


def table_before(ref, rows, small=True):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    t.style = "Table Grid"
    for ri, r in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(r):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]
            pp.style = doc.styles["Body Text"]
            run = pp.add_run(str(val))
            run.font.size = Pt(9 if small else 10)
            if ri == 0:
                run.bold = True
    ref._p.addprevious(t._tbl)
    return t


def img_before(ref, path, width=5.5):
    p = ref.insert_paragraph_before("")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Inches(width))
    return p


# ============ CHAPTER 2 (before REQUIREMENT ANALYSIS) ============
r2 = find_h1("REQUIREMENT ANALYSIS")
para_before(r2, "Dataset Construction (PSM2 Enhancement)", "Heading 2")
para_before(r2,
    "For PSM2, the training dataset was substantially expanded and re-designed to "
    "test the hypothesis that locally-sourced Malaysian data improves detection of "
    "local health misinformation. The dataset was assembled from three sources and "
    "tagged by source, label (0 = FAKE, 1 = REAL), and automatically-detected "
    "language (Malay, English, or mixed), giving 937 claims in total.")
table_before(r2, [
    ["Source", "Description", "Language", "Fake", "Real", "Total"],
    ["CoAID", "Global fact-check corpus (US, COVID-focused)", "English", "200", "200", "400"],
    ["Sebenarnya.my", "Official Malaysian government fact-check portal", "Malay", "250", "0", "250"],
    ["Curated", "Hand-written, source-verified claims", "Malay + English", "110", "177", "287"],
    ["Total", "", "460 MY / 393 EN", "560", "377", "937"],
])
para_before(r2, "Table 2.1: Composition of the enhanced dataset by source.", "Caption")

para_before(r2, "Collecting Malaysian Data from Sebenarnya.my", "Heading 3")
para_before(r2,
    "Malaysian health hoaxes were collected reproducibly from Sebenarnya.my, the "
    "government's official misinformation-debunking portal, through its public "
    "WordPress REST API. Only posts in the Health (Kesihatan) category tagged PALSU "
    "(false) were retrieved, yielding 250 confirmed-false claims. Because each title "
    "states the claim followed by the ruling (e.g., \u201CDakwaan Vaksin Mempunyai "
    "Cip ID Adalah Tidak Benar\u201D), the verdict phrasing was stripped so that only "
    "the bare claim remained. This prevents the model from learning the ruling text "
    "(\u201CAdalah Tidak Benar\u201D) instead of the claim itself, which is essential "
    "for generalising to real, un-annotated WhatsApp messages.")

para_before(r2, "Curated Verified Claims", "Heading 3")
para_before(r2,
    "Because Sebenarnya.my publishes only debunked (fake) content, the verified true "
    "claims were curated manually, each checked against guidance from the World Health "
    "Organization (WHO), the Ministry of Health Malaysia (KKM), and the CDC. Topics "
    "were spread across nutrition, chronic disease, vaccination, maternal and child "
    "health, mental health, and medication safety, and the curated set is "
    "approximately 71% Malay by design to reflect the target audience and balance "
    "CoAID's English bias.")

para_before(r2, "Three-Model Experimental Design", "Heading 3")
para_before(r2,
    "To isolate the effect of local data, three models were trained with an identical "
    "architecture (multilingual BERT) and identical hyperparameters, differing only in "
    "training data: M1 on CoAID only, M2 on the local data only, and M3 on the combined "
    "set. Two controls ensure a fair comparison. First, to prevent data leakage, the "
    "dataset was de-duplicated on normalised text and a single shared, stratified "
    "hold-out test set (141 claims) was withheld from all three models, with a runtime "
    "assertion that training and test sets never overlap. Second, because the data is "
    "imbalanced (60% fake), a class-weighted loss was used during training, and "
    "imbalance-robust metrics (macro-F1 and balanced accuracy) are reported alongside "
    "accuracy. The results of this experiment are presented in Chapter 5.")
table_before(r2, [
    ["Model", "Training data", "Fake", "Real", "Total"],
    ["M1", "CoAID only (global)", "200", "200", "400"],
    ["M2", "Curated + Sebenarnya (local)", "360", "177", "537"],
    ["M3", "Combined (all)", "560", "377", "937"],
])
para_before(r2, "Table 2.2: Training data for each of the three models.", "Caption")

# ============ CHAPTER 4 (before RESULTS AND DISCUSSION) ============
r4 = find_h1("RESULTS AND DISCUSSION")
para_before(r4, "System Message-Handling Flow (PSM2)", "Heading 2")
para_before(r4,
    "Figure 4.X summarises how a message is handled end-to-end. Any user with a phone "
    "number forwards a health message to the RapidTruth WhatsApp number. The WhatsApp "
    "gateway delivers it to the FastAPI backend, which parses and cleans the input "
    "(text is used directly; images are processed with OCR, PDFs are extracted, and "
    "links are fetched). The cleaned claim is classified by the BERT model to produce a "
    "verdict and a Truth Score, evidence is retrieved from the verified-facts database, "
    "and the composed reply is returned to the user.")
img_before(r4, IMG, width=5.3)
para_before(r4, "Figure 4.X: RapidTruth message-handling flow.", "Caption")

para_before(r4, "Use Case: Fact-check a Health Message", "Heading 3")
para_before(r4,
    "Table 4.X describes the main use case. The primary actor is any member of the "
    "public; the goal is to obtain a trustworthy verdict on a health message.")
table_before(r4, [
    ["Step", "Actor", "System"],
    ["1", "Forwards a health message (text, image, PDF, or link).", "\u2014"],
    ["2", "\u2014", "Gateway delivers the message to the backend."],
    ["3", "\u2014", "Parses and cleans the input into plain claim text."],
    ["4", "\u2014", "Classifies the claim; produces verdict + Truth Score."],
    ["5", "\u2014", "Retrieves supporting evidence from the database (RAG)."],
    ["6", "\u2014", "Composes and sends the reply on WhatsApp."],
    ["7", "Reads the verdict, score, and evidence.", "\u2014"],
])
para_before(r4, "Table 4.X: Main use case \u2014 fact-check a health message.", "Caption")
para_before(r4,
    "Alternate flows handle each input type (OCR for images, extraction for PDFs, "
    "fetching for links), an UNCERTAIN verdict when confidence is between thresholds, "
    "and a safe advisory when no matching evidence is found.")

# ============ APPENDICES (append at end) ============
doc.add_heading("Appendix A: System Setup and Installation", level=2)
for line in [
    "The system runs via Docker (PostgreSQL, Redis, and the WhatsApp gateway) with a "
    "FastAPI application and a fine-tuned BERT model. Setup steps:",
    "1. Start infrastructure:  docker compose up postgres redis -d",
    "2. Configure environment: copy .env.example to .env and set WHATSAPP_PROVIDER, "
    "the Cloud API token and phone number ID, and BERT_MODEL_PATH=ml/model_m3.",
    "3. Install dependencies:  pip install -r requirements.txt",
    "4. Run the app:  uvicorn app.main:app --port 8000  (health check at /health).",
    "5. Connect WhatsApp: register the webhook URL in the Meta app and subscribe to the "
    "messages field.",
    "6. Build data and train: python ml/build_experiment_data.py, then "
    "python ml/experiment.py and python ml/train_production.py.",
]:
    doc.add_paragraph(line, style="Body Text")

doc.add_heading("Appendix B: User Study Questionnaire", level=2)
doc.add_paragraph(
    "A user study compares the global model (M1) against the combined model (M3) with "
    "ten participants (five per model). Each participant tests four input types (text, "
    "image, PDF, link) and completes a five-point Likert questionnaire covering "
    "perceived accuracy, trust, usefulness of evidence, ease of use, and UI/UX, plus "
    "open feedback.", style="Body Text")

doc.add_heading("Appendix C: Dataset Sample", level=2)
t = doc.add_table(rows=0, cols=3); t.style = "Table Grid"
sample = [
    ["Claim", "Language", "Label"],
    ["Minum air rebusan bawang putih boleh membunuh virus COVID-19.", "Malay", "FAKE"],
    ["Bersenam 30 minit sehari mengurangkan risiko penyakit jantung.", "Malay", "REAL"],
    ["Vaksin Mempunyai Cip ID", "Malay", "FAKE"],
    ["Regular handwashing with soap reduces infection risk.", "English", "REAL"],
    ["Drinking bleach kills coronavirus.", "English", "FAKE"],
]
for ri, r in enumerate(sample):
    cells = t.add_row().cells
    for i, val in enumerate(r):
        cells[i].text = ""
        pp = cells[i].paragraphs[0]; pp.style = doc.styles["Body Text"]
        run = pp.add_run(val); run.font.size = Pt(9)
        if ri == 0:
            run.bold = True
doc.add_paragraph("Table C.1: Representative sample of the tagged dataset.", style="Caption")

doc.save(PATH)
print("Added Chapter 2, Chapter 4, and Appendices content.")
