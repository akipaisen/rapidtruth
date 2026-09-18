# -*- coding: utf-8 -*-
"""Build RapidTruth IEEE 2-column technical paper, structured like Khuhan's."""
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

d=docx.Document()
# ---- page: A4, IEEE margins ----
s=d.sections[0]
s.page_height=Inches(11.69); s.page_width=Inches(8.27)
for m in ("top_margin","bottom_margin"): setattr(s,m,Inches(0.75))
for m in ("left_margin","right_margin"): setattr(s,m,Inches(0.62))
st=d.styles["Normal"]; st.font.name="Times New Roman"; st.font.size=Pt(10)

def para(text="",align=AL.JUSTIFY,size=10,bold=False,italic=False,space_after=6,before=0):
    p=d.add_paragraph(); p.alignment=align
    pf=p.paragraph_format; pf.space_after=Pt(space_after); pf.space_before=Pt(before); pf.line_spacing=1.0
    r=p.add_run(text); r.font.size=Pt(size); r.bold=bold; r.italic=italic
    return p
def lead(p,label,rest,size=10):
    r=p.add_run(label); r.bold=True; r.italic=True; r.font.size=Pt(size)
    r2=p.add_run(rest); r2.font.size=Pt(size)
def heading(num,text):
    p=d.add_paragraph(); p.alignment=AL.CENTER
    pf=p.paragraph_format; pf.space_before=Pt(10); pf.space_after=Pt(4)
    r=p.add_run(f"{num}.\u2003{text.upper()}"); r.bold=True; r.font.size=Pt(10); r.font.name="Times New Roman"
    return p
def subheading(letter,text):
    p=d.add_paragraph(); pf=p.paragraph_format; pf.space_before=Pt(6); pf.space_after=Pt(3)
    r=p.add_run(f"{letter}. "); r.italic=True; r.font.size=Pt(10)
    r2=p.add_run(text); r2.italic=True; r2.font.size=Pt(10)
    return p

# ================= TITLE / AUTHOR (1 column) =================
t=para("RapidTruth: A Bilingual Malay\u2013English Health Misinformation Fact-Checker on WhatsApp Using Fine-Tuned Multilingual BERT",
       AL.CENTER,size=20,space_after=10)
para("Hazmie Lutfy Bin Sazalee",AL.CENTER,size=11,space_after=0)
para("Faculty of Artificial Intelligence and Cyber Security",AL.CENTER,size=10,space_after=0)
para("Universiti Teknikal Malaysia Melaka (UTeM)",AL.CENTER,size=10,space_after=0)
para("Melaka, Malaysia",AL.CENTER,size=10,space_after=0)
para("b032410836@student.utem.edu.my",AL.CENTER,size=10,space_after=10)

ab=d.add_paragraph(); ab.alignment=AL.JUSTIFY; ab.paragraph_format.space_after=Pt(4)
lead(ab,"Abstract\u2014",
 "Health misinformation spreads rapidly on WhatsApp in Malaysia, often in the Malay language, yet "
 "most automated detection models are trained on English data and generalise poorly to local claims. "
 "This paper presents RapidTruth, a bilingual (Malay and English) health-misinformation fact-checker "
 "deployed on WhatsApp. A fine-tuned multilingual BERT classifier assigns each message a Truth Score "
 "and a REAL / FAKE / UNCERTAIN verdict, supported by a retrieval-augmented evidence module over a "
 "PostgreSQL fact base and a FAISS-based virality tracker; the system also accepts images, PDFs and "
 "article links. To test whether locally-sourced data improves detection, three architecturally "
 "identical models were trained on different data slices \u2014 a global corpus (CoAID), local "
 "Malaysian data, and the two combined. On a shared 141-claim test set, the combined model raised "
 "overall accuracy from 53.9% to 92.9% (macro-F1 0.53\u21920.93) and Malay-language accuracy from "
 "17.7% to 95.2%. A user-experience study with ten participants indicated that the tool reduced their "
 "uncertainty about health messages.",size=9)
kw=d.add_paragraph(); kw.alignment=AL.JUSTIFY; kw.paragraph_format.space_after=Pt(6)
lead(kw,"Keywords\u2014",
 "health misinformation, multilingual BERT, WhatsApp bot, low-resource NLP, Malay language, "
 "retrieval-augmented generation",size=9)

# ================= switch to 2 columns =================
sec2=d.add_section(WD_SECTION.CONTINUOUS)
sp=sec2._sectPr; cols=sp.find(qn("w:cols"))
if cols is None: cols=OxmlElement("w:cols"); sp.append(cols)
cols.set(qn("w:num"),"2"); cols.set(qn("w:space"),"360")

# ---- I. INTRODUCTION ----
heading("I","Introduction")
para("Instant-messaging platforms, and WhatsApp in particular, have become a primary channel through "
 "which health information \u2014 and health misinformation \u2014 circulates in Malaysia. Forwarded "
 "messages promoting miracle cures, anti-vaccine claims and unverified remedies can reach large "
 "audiences within minutes, and a substantial share of this content is written in Malay.")
para("Existing automated misinformation-detection research, however, is dominated by English-language "
 "resources such as the CoAID COVID-19 dataset [1]. Models trained on such data can read multilingual "
 "text but have never learned what Malaysian, Malay-language health hoaxes look like, and therefore "
 "fail to detect them. The population most exposed to local health misinformation is thus the least "
 "protected by current tools.")
para("This paper addresses that gap with RapidTruth, a bilingual health fact-checker that operates "
 "inside WhatsApp, where the misinformation actually spreads. The main contributions are: (i) a "
 "WhatsApp-native, bilingual (Malay + English) fact-checking system combining a fine-tuned "
 "multilingual BERT classifier, retrieval-augmented evidence and virality tracking; and (ii) a "
 "controlled three-model experiment showing that supplementing a global dataset with locally-sourced "
 "Malaysian data raises health-misinformation detection accuracy from 54% to 93% overall, and from "
 "18% to 95% on Malay-language claims.")

# ---- II. RELATED WORK ----
heading("II","Related Work")
para("Several fact-checking efforts exist in Malaysia. The government portal Sebenarnya.my publishes "
 "verified debunkings, but it is a manual, web-based repository rather than an automated tool, and it "
 "is not integrated with the messaging apps where hoaxes spread. Chatbot-style services such as AIFA "
 "and community efforts such as MyCheck provide partial coverage but are not open bilingual machine-"
 "learning classifiers for health content.")
para("On the modelling side, transformer language models such as BERT [2] and multilingual variants "
 "[3] have become standard for text classification, and datasets such as CoAID [1] enabled COVID-19 "
 "misinformation detection in English. To the best of our knowledge, no prior system combines a "
 "bilingual Malay\u2013English machine-learning classifier, evidence retrieval and a WhatsApp "
 "deployment for the Malaysian health context. Table I summarises the comparison.")

# comparison table
tbl=d.add_table(rows=6,cols=5); tbl.style="Table Grid"
hdr=["Platform","ML classifier","Bilingual (MS/EN)","Evidence","On WhatsApp"]
rows=[["Sebenarnya.my","No","\u2014","Yes","No"],
      ["AIFA chatbot","Partial","Partial","Partial","Yes"],
      ["MyCheck","No","Partial","Yes","No"],
      ["CoAID-based models","Yes","No (EN)","No","No"],
      ["RapidTruth (this work)","Yes","Yes","Yes","Yes"]]
for j,h in enumerate(hdr):
    c=tbl.cell(0,j); c.text=h
    for p in c.paragraphs:
        for r in p.runs: r.font.bold=True; r.font.size=Pt(8)
for i,rw in enumerate(rows,1):
    for j,v in enumerate(rw):
        c=tbl.cell(i,j); c.text=v
        for p in c.paragraphs:
            for r in p.runs: r.font.size=Pt(8)
cap=para("TABLE I.  Comparison of Existing Platforms with RapidTruth",AL.CENTER,size=8,space_after=6,before=2)

# ---- III. METHODOLOGY ----
heading("III","Methodology / Proposed Method")
subheading("A","Data Collection")
para("A dataset of 937 health claims was assembled from three sources and tagged by source, label "
 "(0 = FAKE, 1 = REAL) and automatically detected language. The global component is 400 claims from "
 "CoAID [1]. The local component is 250 confirmed Malaysian health hoaxes collected reproducibly from "
 "Sebenarnya.my through its public WordPress REST API, restricted to the Health category tagged as "
 "false. Because each portal title states the claim followed by the ruling, the verdict phrasing was "
 "stripped so that the model learns the claim rather than the ruling text. The third component is 287 "
 "hand-curated bilingual claims verified against WHO, KKM and CDC guidance, deliberately Malay-heavy "
 "to balance CoAID's English bias. The final set contains 560 fake and 377 real claims (approximately "
 "60/40), across 460 Malay, 393 English and 84 mixed-language items.")
subheading("B","System Design and Analysis")
para("The classifier is a fine-tuned bert-base-multilingual-cased model. At inference, the input text "
 "is tokenised and passed through BERT to produce logits for the FAKE and REAL classes; a softmax "
 "yields class probabilities, and the Truth Score is the probability of the REAL class multiplied by "
 "100. A verdict of REAL is returned when the REAL probability is at least 0.6, FAKE when the FAKE "
 "probability is at least 0.6, and UNCERTAIN otherwise. Classification is complemented by a "
 "retrieval-augmented generation (RAG) module that extracts medical keywords and performs a "
 "full-text search over a PostgreSQL table of verified facts to return supporting evidence, and by a "
 "FAISS module that embeds messages with a multilingual sentence-transformer and flags repeatedly "
 "forwarded (viral) claims. Beyond plain text, the system accepts images (Tesseract OCR), PDF "
 "documents (PyMuPDF) and article URLs (trafilatura [4]).")
subheading("C","Solution and Application")
para("The components are orchestrated by an asynchronous FastAPI backend and delivered through the "
 "official WhatsApp Business Cloud API. A user forwards a health message to the RapidTruth number; the "
 "gateway delivers it to the backend, which cleans and classifies the text, retrieves evidence, and "
 "returns a verdict, Truth Score and evidence within seconds. Migrating from a self-hosted gateway to "
 "the Cloud API removed a privacy-masking limitation that had previously blocked replies to arbitrary "
 "users, enabling public operation.")

# ---- IV. RESULTS ----
heading("IV","Analysis and Results")
para("To isolate the effect of local data, three models with identical architecture and "
 "hyperparameters were trained, differing only in training data: M1 on CoAID only, M2 on the local "
 "data only, and M3 on the combined set. The 937 claims were split 85/15 into 796 training and 141 "
 "test claims using a shared, stratified hold-out withheld from all models, with a no-leakage "
 "guarantee. Because the data is imbalanced, a class-weighted cross-entropy loss was used and "
 "imbalance-robust metrics (macro-F1 and balanced accuracy) are reported alongside accuracy.")
# results table
t2=d.add_table(rows=4,cols=5); t2.style="Table Grid"
h2=["Model","Acc.","Macro-F1","Bal. Acc.","Malay Acc."]
r2=[["M1 \u2013 CoAID only","53.9%","0.533","0.537","17.7%"],
    ["M2 \u2013 Local only","68.8%","0.649","0.648","96.8%"],
    ["M3 \u2013 Combined","92.9%","0.927","0.932","95.2%"]]
for j,h in enumerate(h2):
    c=t2.cell(0,j); c.text=h
    for p in c.paragraphs:
        for r in p.runs: r.font.bold=True; r.font.size=Pt(8)
for i,rw in enumerate(r2,1):
    for j,v in enumerate(rw):
        c=t2.cell(i,j); c.text=v
        for p in c.paragraphs:
            for r in p.runs: r.font.size=Pt(8)
para("TABLE II.  Three-Model Comparison on the Shared Test Set",AL.CENTER,size=8,space_after=6,before=2)
para("The global-only model (M1) achieved only 53.9% accuracy and, critically, 17.7% on Malay claims "
 "\u2014 below random \u2014 confirming that a model trained solely on foreign data systematically "
 "fails on Malaysian health misinformation. The combined model (M3) performed best on every metric, "
 "with 92.9% accuracy, macro-F1 0.927 and 95.2% Malay accuracy. On the confusion matrix (FAKE as the "
 "positive class), M3 caught 77 of 84 fakes (recall 0.92) while wrongly flagging only 3 of 57 genuine "
 "claims (precision 0.96).")
para("A user-experience study was conducted with ten participants who each checked six self-selected "
 "health messages. Aggregated over the 60 message-checks, 41.7% of participants were unsure of a "
 "message before consulting the bot, whereas the bot returned a decisive verdict in over 98% of cases "
 "(only 1.7% UNCERTAIN). Because participants used their own messages, no ground-truth accuracy is "
 "computed from this study; its purpose is to gauge user experience, which indicated that the tool "
 "helped users move from uncertainty to a definite answer.")

# ---- V. DISCUSSION ----
heading("V","Discussion")
para("The experiment shows that the decisive factor is not model size but data locality: the same "
 "architecture fails or succeeds depending on whether it has seen local, Malay-language examples. "
 "This has practical implications for other low-resource languages, where translating or importing "
 "English datasets is insufficient. Limitations include a dataset that remains COVID-heavy, a small "
 "user study without controlled ground-truth messages, and evidence coverage limited to the curated "
 "fact base. Future work includes expanding and diversifying the local dataset, adding stronger "
 "warning cues to discourage sharing of flagged messages, and a larger controlled user study.")

# ---- VI. CONCLUSION ----
heading("VI","Conclusion")
para("RapidTruth demonstrates a bilingual, WhatsApp-native health-misinformation fact-checker for the "
 "Malaysian context. A controlled three-model experiment establishes that supplementing global data "
 "with locally-sourced Malaysian data raises overall accuracy from 54% to 93% and Malay-language "
 "accuracy from 18% to 95%. The system integrates classification, evidence retrieval and virality "
 "tracking, accepts multiple input types, and is deployed on the official WhatsApp Business Cloud API, "
 "providing a reusable foundation for local-language misinformation detection.")

# ---- REFERENCES ----
heading("References","")
refs=[
 "L. Cui and D. Lee, \u201cCoAID: COVID-19 Healthcare Misinformation Dataset,\u201d arXiv:2006.00885, 2020.",
 "J. Devlin, M.-W. Chang, K. Lee and K. Toutanova, \u201cBERT: Pre-training of Deep Bidirectional "
 "Transformers for Language Understanding,\u201d in NAACL-HLT, 2019.",
 "A. Conneau et al., \u201cUnsupervised Cross-lingual Representation Learning at Scale,\u201d in ACL, 2020.",
 "A. Barbaresi, \u201cTrafilatura: A Web Scraping Library and Command-Line Tool for Text Discovery and "
 "Extraction,\u201d in ACL-IJCNLP System Demonstrations, 2021.",
 "M. Sokolova and G. Lapalme, \u201cA Systematic Analysis of Performance Measures for Classification "
 "Tasks,\u201d Information Processing & Management, vol. 45, no. 4, pp. 427\u2013437, 2009.",
 "K. H. Brodersen, C. S. Ong, K. E. Stephan and J. M. Buhmann, \u201cThe Balanced Accuracy and Its "
 "Posterior Distribution,\u201d in ICPR, 2010, pp. 3121\u20133124.",
]
for i,rf in enumerate(refs,1):
    p=d.add_paragraph(); p.alignment=AL.JUSTIFY; p.paragraph_format.space_after=Pt(2)
    r=p.add_run(f"[{i}] "); r.font.size=Pt(8)
    r2=p.add_run(rf); r2.font.size=Pt(8)

d.save(r"C:\Users\Admin\Documents\RapidTruth\RapidTruth_IEEE_Paper_v4.docx")
print("IEEE paper v4 built")
