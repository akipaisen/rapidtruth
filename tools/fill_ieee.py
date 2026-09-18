# -*- coding: utf-8 -*-
"""Fill the official IEEE conference template with the RapidTruth paper.
Preserves the template's 2-column layout; wide tables are placed full-width
via continuous section breaks."""
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"C:\Users\Admin\Documents\RapidTruth\tools\conference-template-a4.docx"
OUT = r"C:\Users\Admin\Documents\RapidTruth\RapidTruth_IEEE_Paper.docx"
doc = docx.Document(SRC)

TITLE = ("RapidTruth: A Bilingual WhatsApp-Based Health Misinformation "
         "Detection System Using Multilingual BERT and Locally-Sourced "
         "Malaysian Data")
AUTHOR_LINES = [
    "Hazmie Lutfy Bin Sazalee",
    "Faculty of Artificial Intelligence and Cyber Security",
    "Universiti Teknikal Malaysia Melaka (UTeM)",
    "Melaka, Malaysia",
    "hazmielutfy@gmail.com",
]
ABSTRACT = (
    "Health misinformation spreads rapidly on WhatsApp in Malaysia, often in "
    "the Malay language, yet most detection models are trained on English, "
    "foreign datasets. This paper presents RapidTruth, a WhatsApp-native "
    "fact-checking system that classifies forwarded health messages as real or "
    "fake and returns an evidence-backed Truth Score, combining a fine-tuned "
    "multilingual BERT classifier with retrieval-augmented evidence and a "
    "virality check. To test whether locally-sourced data improves detection, a "
    "tagged dataset of 937 claims was assembled from the global CoAID corpus, "
    "250 confirmed Malaysian hoaxes scraped from the government portal "
    "Sebenarnya.my, and 287 hand-curated bilingual claims; three otherwise-"
    "identical models were trained on different slices of it. The model trained "
    "on the combined data achieved 92.9% accuracy (0.927 macro-F1) overall and "
    "95.2% on Malay-language claims, versus 53.9% and only 17.7% for the "
    "global-only baseline. The system was deployed publicly through the "
    "WhatsApp Business Cloud API.")
KEYWORDS = ("health misinformation, fake news detection, multilingual BERT, "
            "WhatsApp, Malay NLP, retrieval-augmented generation")

# ---------- helpers ----------
def set_multiline(p, lines):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    for i, ln in enumerate(lines):
        run = p.add_run(ln)
        if i < len(lines) - 1:
            run.add_break()

def set_text(p, text):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    p.add_run(text)

# ---------- front matter ----------
paras = doc.paragraphs
title_p = next(p for p in paras if p.style.name == "paper title")
set_text(title_p, TITLE)

authors = [p for p in paras if p.style.name == "Author" and "line 1:" in p.text]
set_multiline(authors[0], AUTHOR_LINES)
for p in authors[1:]:
    set_text(p, "")
# remove the "*Note: Sub-titles..." author note
for p in paras:
    if p.style.name == "Author" and p.text.strip().startswith("*Note"):
        set_text(p, "")

abstract_p = next(p for p in paras if p.style.name == "Abstract")
set_text(abstract_p, "")
r = abstract_p.add_run("Abstract\u2014"); r.bold = True; r.italic = True
abstract_p.add_run(ABSTRACT)

kw_p = next(p for p in paras if p.style.name == "Keywords")
set_text(kw_p, "")
r = kw_p.add_run("Keywords\u2014"); r.bold = True; r.italic = True
kw_p.add_run(KEYWORDS)

# ---------- locate body region ----------
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def has_sectpr(p):
    ppr = p._p.find(W + "pPr")
    return ppr is not None and ppr.find(W + "sectPr") is not None
# the last paragraph carrying a sectPr with cols=2 = end of the body 2-col section
ref = None
for p in paras:
    if has_sectpr(p):
        sect = p._p.find(W + "pPr").find(W + "sectPr")
        cols = sect.find(W + "cols")
        if cols is not None and cols.get(W + "num") == "2":
            ref = p
assert ref is not None, "body section break not found"

# delete everything between Keywords and ref (placeholder body + table)
body = doc.element.body
node = kw_p._p.getnext()
while node is not None and node is not ref._p:
    nxt = node.getnext()
    body.remove(node)
    node = nxt

# ---------- insertion helpers (before ref) ----------
def add_para(text, style):
    return ref.insert_paragraph_before(text, style=style)

def colbreak(num):
    p = ref.insert_paragraph_before("")
    pPr = p._p.get_or_add_pPr()
    sect = OxmlElement("w:sectPr")
    typ = OxmlElement("w:type"); typ.set(qn("w:val"), "continuous"); sect.append(typ)
    cols = OxmlElement("w:cols"); cols.set(qn("w:num"), str(num))
    if num > 1:
        cols.set(qn("w:space"), "360")
    sect.append(cols)
    pPr.append(sect)

def _set_borders(t):
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0"); e.set(qn("w:color"), "000000")
        borders.append(e)
    tblPr.append(borders)

def build_table(rows):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    _set_borders(t)
    for ri, r in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(r):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]
            run = pp.add_run(str(val)); run.font.size = Pt(8)
            if ri == 0:
                run.bold = True
    return t

def caption(text):
    p = add_para(text, "Body Text")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p.runs:
        r.font.size = Pt(8); r.bold = True

def table_full(rows, cap):
    caption(cap)
    colbreak(2)                      # close 2-col text section
    t = build_table(rows)
    ref._p.addprevious(t._tbl)       # table into the 1-col island
    colbreak(1)                      # close 1-col island -> resume 2-col

def table_inline(rows, cap):
    caption(cap)
    t = build_table(rows)
    ref._p.addprevious(t._tbl)

# ---------- body content ----------
add_para("Introduction", "Heading 1")
add_para(
    "Misinformation about health \u2014 miracle cures, anti-vaccine rumours, and "
    "viral hoaxes \u2014 circulates widely on WhatsApp in Malaysia, frequently in "
    "Malay. Existing automated detectors are largely trained on English, Western "
    "datasets and generalise poorly to Malaysian-language claims, leaving the "
    "population most exposed to local health misinformation least served. The "
    "World Health Organization characterises this environment as an "
    "\u201Cinfodemic\u201D [7].", "Body Text")
add_para(
    "RapidTruth addresses this gap with a WhatsApp-native system requiring no app "
    "installation: a user forwards a suspicious health message \u2014 as text, "
    "image, PDF, or link \u2014 and receives a verdict (REAL / FAKE / UNCERTAIN), "
    "a Truth Score, and supporting evidence. The central research question is "
    "whether supplementing a global dataset with locally-sourced Malaysian data "
    "measurably improves detection of Malaysian health misinformation. The "
    "contributions are: (1) a reproducible method for collecting Malaysian health "
    "hoaxes from the official government fact-check portal; (2) a tagged bilingual "
    "dataset of 937 claims; (3) a controlled three-model experiment quantifying "
    "the effect of local data; and (4) a publicly deployed WhatsApp system built "
    "on the official Cloud API.", "Body Text")

add_para("Related Work", "Heading 1")
add_para(
    "Fake-news detection has been widely studied using transformer models such as "
    "BERT [2]. CoAID (COVID-19 Healthcare Misinformation Dataset) [1] is a common "
    "benchmark but is English and COVID-centric. Multilingual BERT enables "
    "cross-lingual classification [3], but performance on low-resource languages "
    "depends heavily on in-language training data. Prior WhatsApp fact-checking "
    "efforts often rely on human tiplines; RapidTruth instead performs automated "
    "classification and explicitly measures the contribution of locally-sourced "
    "Malay data against a global baseline under identical conditions.", "Body Text")

add_para("Methodology", "Heading 1")
add_para("System Architecture", "Heading 2")
add_para(
    "RapidTruth uses a FastAPI backend [10] connected to WhatsApp. An incoming "
    "message is parsed to plain text (OCR for images, extraction for PDFs, article "
    "fetching for links), classified by a fine-tuned mBERT model to produce a "
    "Truth Score = P(REAL) \u00d7 100, matched against a verified-facts database "
    "via retrieval-augmented evidence (RAG), and checked for virality using a "
    "FAISS index [5]. The composed reply is returned through the WhatsApp API.",
    "Body Text")

add_para("Dataset Construction", "Heading 2")
add_para(
    "The dataset was assembled from three sources and tagged by source, label "
    "(0 = FAKE, 1 = REAL), and auto-detected language. CoAID [1] provided the "
    "global baseline. Malaysian hoaxes were collected reproducibly from "
    "Sebenarnya.my [9] via its public REST API, retrieving Health-category posts "
    "tagged PALSU (false); verdict phrasing was stripped so the model learns the "
    "claim, not the ruling. Verified true claims were hand-curated and checked "
    "against WHO, KKM [8], and CDC guidance.", "Body Text")
table_full([
    ["Source", "Language", "Fake", "Real", "Total"],
    ["CoAID (global)", "English", "200", "200", "400"],
    ["Sebenarnya.my (local)", "Malay", "250", "0", "250"],
    ["Curated (manual)", "Malay + English", "110", "177", "287"],
    ["Total", "460 MY / 393 EN", "560", "377", "937"],
], "TABLE I.  DATASET COMPOSITION BY SOURCE")
table_full([
    ["Language", "Fake", "Real", "Total"],
    ["Malay (ms)", "328", "132", "460"],
    ["English (en)", "205", "188", "393"],
    ["Mixed", "27", "57", "84"],
    ["Total", "560", "377", "937"],
], "TABLE II.  FULL DATASET BY LANGUAGE AND LABEL")
add_para(
    "The curated set is ~71% Malay by design and real-heavy (177 real / 110 fake) "
    "to supply verified true claims, since Sebenarnya.my publishes only debunked "
    "content. The overall corpus is 60% fake / 40% real.", "Body Text")

add_para("Model Training and the Three-Model Experiment", "Heading 2")
add_para(
    "Three models were trained with the same architecture (bert-base-multilingual-"
    "cased [2], via the Transformers library [6]) and identical hyperparameters, "
    "differing only in training data, to isolate the effect of local data.",
    "Body Text")
table_full([
    ["Model", "Training data", "Fake", "Real", "Total"],
    ["M1", "CoAID only (global)", "200", "200", "400"],
    ["M2", "Curated + Sebenarnya (local)", "360", "177", "537"],
    ["M3", "Combined (all)", "560", "377", "937"],
], "TABLE III.  TRAINING DATA PER MODEL")
add_para(
    "Hyperparameters: maximum sequence length 256; 3 epochs; learning rate "
    "2\u00d710\u207b\u2075; batch size 8; AdamW (weight decay 0.01). A class-"
    "weighted cross-entropy loss counters class imbalance. Thresholds: "
    "P(REAL) \u2265 0.6 \u2192 REAL, \u2264 0.4 \u2192 FAKE, else UNCERTAIN. A "
    "single shared, stratified hold-out test set of 141 claims (84 fake, 57 real) "
    "was withheld from all three models; the data was de-duplicated and a runtime "
    "assertion guaranteed no train-test overlap (no data leakage).", "Body Text")

add_para("Results and Discussion", "Heading 1")
table_full([
    ["Model", "Acc.", "Macro-F1", "Bal. Acc.", "F1(Fake)", "F1(Real)", "Malay Acc."],
    ["M1 \u2013 CoAID only", "53.9%", "0.533", "0.537", "0.586", "0.480", "17.7%"],
    ["M2 \u2013 Local only", "68.8%", "0.649", "0.648", "0.766", "0.532", "96.8%"],
    ["M3 \u2013 Combined", "92.9%", "0.927", "0.932", "0.939", "0.915", "95.2%"],
], "TABLE IV.  MODEL PERFORMANCE ON THE SHARED TEST SET")
table_full([
    ["", "Pred. FAKE", "Pred. REAL"],
    ["Actual FAKE", "TP = 77", "FN = 7"],
    ["Actual REAL", "FP = 3", "TN = 54"],
], "TABLE V.  CONFUSION MATRIX OF M3 (FAKE = POSITIVE)")
add_para(
    "The global-only model M1 reached only 53.9% accuracy and, critically, 17.7% "
    "on Malay claims \u2014 below random \u2014 as it systematically labels "
    "unfamiliar Malay claims as REAL, passing nearly all Malay hoaxes as true. "
    "Local data alone (M2) raised Malay accuracy to 96.8% but lowered overall "
    "accuracy and produced more false positives. The combined model (M3) was best "
    "on every metric, with a FAKE precision of 0.96 and recall of 0.92. This "
    "confirms the hypothesis: combining global and locally-sourced Malaysian data "
    "raises overall accuracy from 54% to 93% and Malay-language accuracy from 18% "
    "to 95%.", "Body Text")
add_para(
    "For deployment, WhatsApp's Linked Identifier privacy masking initially "
    "prevented replies to third-party senders on a self-hosted gateway; migrating "
    "to the official WhatsApp Business Cloud API [11] resolved this, and the "
    "pipeline was verified end-to-end with a real inbound message classified and "
    "answered automatically. Limitations include a modest test set, author-"
    "compiled (though source-verified) curated claims, a small evidence base, and "
    "single-run evaluation.", "Body Text")

add_para("Conclusion", "Heading 1")
add_para(
    "RapidTruth demonstrates that locally-sourced Malaysian data substantially "
    "improves bilingual health-misinformation detection, and that a practical "
    "public WhatsApp deployment is achievable via the official Cloud API. Future "
    "work includes expanding the dataset and evidence base, a user study "
    "comparing the models with real participants, multi-seed evaluation, and "
    "robustness testing against noisy message formatting.", "Body Text")

# References
add_para("References", "Heading 1")
REFS = [
    "L. Cui and D. Lee, \u201CCoAID: COVID-19 Healthcare Misinformation Dataset,\u201D arXiv:2006.00885, 2020.",
    "J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, \u201CBERT: Pre-training of Deep Bidirectional Transformers for Language Understanding,\u201D in Proc. NAACL-HLT, 2019, pp. 4171\u20134186.",
    "T. Pires, E. Schlinger, and D. Garrette, \u201CHow Multilingual is Multilingual BERT?,\u201D in Proc. ACL, 2019, pp. 4996\u20135001.",
    "N. Reimers and I. Gurevych, \u201CSentence-BERT: Sentence Embeddings using Siamese BERT-Networks,\u201D in Proc. EMNLP-IJCNLP, 2019, pp. 3982\u20133992.",
    "J. Johnson, M. Douze, and H. J\u00e9gou, \u201CBillion-scale similarity search with GPUs,\u201D IEEE Trans. Big Data, vol. 7, no. 3, pp. 535\u2013547, 2021.",
    "T. Wolf et al., \u201CTransformers: State-of-the-Art Natural Language Processing,\u201D in Proc. EMNLP: System Demonstrations, 2020, pp. 38\u201345.",
    "World Health Organization, \u201CInfodemic,\u201D WHO Health Topics. [Online]. Available: https://www.who.int/health-topics/infodemic",
    "Ministry of Health Malaysia (KKM), \u201CMyHealth Portal.\u201D [Online]. Available: https://www.myhealth.gov.my",
    "Malaysian Communications and Multimedia Commission, \u201CSebenarnya.my.\u201D [Online]. Available: https://sebenarnya.my",
    "S. Ram\u00edrez, \u201CFastAPI.\u201D [Online]. Available: https://fastapi.tiangolo.com",
    "Meta Platforms, \u201CWhatsApp Business Platform \u2014 Cloud API.\u201D [Online]. Available: https://developers.facebook.com/docs/whatsapp/cloud-api",
]
for i, rtext in enumerate(REFS, 1):
    p = add_para(rtext, "references")

doc.save(OUT)
print("Saved IEEE paper ->", OUT)
