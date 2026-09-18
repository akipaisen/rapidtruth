# -*- coding: utf-8 -*-
"""SV content corrections: stray 590, split clarity, metric formulas+citations,
54->93 caveat, table-number collision, conclusion tied to objectives, update-fields."""
import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d = docx.Document(PATH)
P = d.paragraphs

def set_text(p, text):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    p.add_run(text)

def find(prefix, contains=None):
    for p in P:
        t = p.text.strip()
        if t.startswith(prefix) and (contains is None or contains in t):
            return p
    return None

def insert_after(p, text, style):
    new_p = OxmlElement("w:p"); p._p.addnext(new_p)
    np = Paragraph(new_p, p._parent)
    try: np.style = style
    except Exception: pass
    np.add_run(text)
    return np

log = []

# 1) Design chapter: 590 -> 937
p = find("The AI core of RapidTruth is a fine-tuned multilingual BERT")
if p:
    set_text(p, "The AI core of RapidTruth is a fine-tuned multilingual BERT classifier "
        "(bert-base-multilingual-cased). The model was fine-tuned on the enhanced dataset of "
        "937 labelled health claims, combining the CoAID COVID-19 misinformation dataset, "
        "locally-sourced Malaysian hoaxes from Sebenarnya.my, and a curated set of bilingual "
        "(Malay and English) health claims, including article-style examples so the model "
        "learns that legitimate health journalism is genuine.")
    log.append("fixed 590->937 in AI Component Design")

# 2) Results: split clarity + remove 590 (validation paragraph)
p = find("The BERT classifier was fine-tuned for five epochs on the 590-sample")
if p:
    set_text(p, "The models were trained on the enhanced 937-claim dataset using an 85/15 "
        "stratified hold-out split \u2014 796 claims for training and a shared test set of 141 "
        "claims withheld from every model \u2014 with class proportions preserved. Hyperparameters "
        "were fixed in advance (three epochs, learning rate 2\u00d710\u207b\u2075, batch size 8, "
        "AdamW optimiser), so no separate tuning set was required; the training loss decreased "
        "steadily from 0.47 to below 0.01. As this is an NLP classification task, the models are "
        "evaluated using accuracy, precision, recall and F1-score, complemented by the "
        "imbalance-robust metrics (macro-F1 and balanced accuracy) defined in Section 5.6. "
        "Per-class classification performance is summarised in Table 5.1.")
    log.append("rewrote validation paragraph: split clarity + removed 590")

# 3) Three-model intro ref: Table 5.1 -> 5.3, and add metric definitions
p = find("Table 5.1 reports the performance of the three models")
if p:
    set_text(p, "Table 5.3 reports the performance of the three models. Because fact-check "
        "portals mostly publish debunked (fake) claims, the data is imbalanced; macro-F1 and "
        "balanced accuracy are therefore reported alongside raw accuracy.")
    insert_after(p,
        "These metrics are defined as follows. For each class c with precision Pc and recall Rc, "
        "the F1-score is F1c = 2\u00b7Pc\u00b7Rc / (Pc + Rc). The macro-F1 is the unweighted mean of "
        "the per-class F1-scores, macro-F1 = (F1_FAKE + F1_REAL) / 2, which weights both classes "
        "equally regardless of their size (Sokolova and Lapalme, 2009). Balanced accuracy is the "
        "mean of the per-class recalls, BACC = (R_FAKE + R_REAL) / 2 (Brodersen et al., 2010). "
        "Both are robust to the 60/40 class imbalance in the dataset. To counter the same "
        "imbalance during training, the models minimised a class-weighted cross-entropy loss, "
        "L = \u2212\u03a3c wc\u00b7yc\u00b7log(\u0177c), where the class weight wc is inversely "
        "proportional to class frequency, so errors on the minority (REAL) class are penalised "
        "more heavily (Japkowicz and Stephen, 2002).",
        p.style.name)
    log.append("Table 5.1->5.3 ref + inserted metric definitions/formulas")

p = find("Table 5.1:", "Comparison of the three models")
if p:
    set_text(p, "Table 5.3: Comparison of the three models on the shared test set.")
    log.append("caption Table 5.1->5.3 (three models)")

# 4) 54->93 caveat
p = find("The global-only model (M1) achieved only 53.9%")
if p:
    set_text(p, p.text.strip() + "  It should be noted that, because M1 was trained only on "
        "English data, its raw accuracy on the bilingual test set is confounded by both language "
        "and class imbalance; the fair basis for comparison is therefore the imbalance-robust "
        "macro-F1 (0.53 \u2192 0.93) and balanced accuracy (0.54 \u2192 0.93), which corroborate the "
        "headline accuracy improvement rather than relying on raw accuracy alone.")
    log.append("added 54->93 interpretation caveat")

# 5) Confusion matrix: Table 5.2 -> 5.4
p = find("Treating FAKE as the positive class")
if p:
    set_text(p, "Treating FAKE as the positive class, the combined model (M3) produced the "
        "confusion matrix shown in Table 5.4.")
    log.append("confusion in-text 5.2->5.4")
p = find("Table 5.2:", "Confusion matrix of the combined model")
if p:
    set_text(p, "Table 5.4: Confusion matrix of the combined model (M3).")
    log.append("caption Table 5.2->5.4 (confusion)")

# 6) User-study table: 5.3 -> 5.5
p = find("Finally, participants rated the system across six constructs")
if p:
    set_text(p, "Finally, participants rated the system across six constructs. The results were "
        "strongly positive: no participant selected \u201cDisagree\u201d or \u201cStrongly "
        "Disagree\u201d on any item. Table 5.5 summarises the mean rating and the proportion of "
        "participants who agreed or strongly agreed for each construct, and Figure 5.5 visualises "
        "the construct means.")
    log.append("user-study in-text 5.3->5.5")
p = find("Table 5.3:", "Mean participant ratings")
if p:
    set_text(p, "Table 5.5: Mean participant ratings by construct (n = 10).")
    log.append("caption Table 5.3->5.5 (user study)")

# 7) Conclusion Summary tied to objectives + PSM2 numbers
p = find("This project set out to design, implement, and evaluate")
if p:
    set_text(p, "This project set out to design, implement, and evaluate a bilingual "
        "WhatsApp-based health-misinformation fact-checker for Malaysia, and each of its "
        "objectives has been met. First, a specialised NLP pipeline based on a fine-tuned "
        "multilingual BERT model was designed for bilingual (Malay and English) health-claim "
        "classification. Second, a user-friendly WhatsApp interface was implemented and, in PSM2, "
        "migrated to the official WhatsApp Business Cloud API so that any member of the public can "
        "reach the bot. Third, the system was evaluated through a controlled three-model "
        "experiment showing that supplementing global data with locally-sourced Malaysian data "
        "raises overall accuracy from 53.9% to 92.9% (macro-F1 0.53 to 0.93) and Malay-language "
        "accuracy from 17.7% to 95.2%; a pilot user study (n = 10) further indicated high "
        "perceived accuracy, trust, and ease of use. Fourth, a verified medical knowledge base was "
        "integrated through Retrieval-Augmented Generation, and multimodal inputs (text, image, "
        "PDF and URL) were supported. RapidTruth therefore meets its objectives and offers a "
        "solid, evidence-based foundation for future enhancement and wider public deployment.")
    log.append("rewrote conclusion summary tied to 4 objectives + PSM2 numbers")

# 8) Add references (alphabetical)
NEW_REFS = [
    "Brodersen, K.H., Ong, C.S., Stephan, K.E. and Buhmann, J.M., 2010. The balanced accuracy and "
    "its posterior distribution. In: 2010 20th International Conference on Pattern Recognition. "
    "IEEE, pp.3121\u20133124.",
    "Japkowicz, N. and Stephen, S., 2002. The class imbalance problem: A systematic study. "
    "Intelligent Data Analysis, 6(5), pp.429\u2013449.",
    "Sokolova, M. and Lapalme, G., 2009. A systematic analysis of performance measures for "
    "classification tasks. Information Processing & Management, 45(4), pp.427\u2013437.",
]
# locate references block
ref_heading = None; appx = None
for i, p in enumerate(P):
    if p.style.name.startswith("Heading 1") and p.text.strip().lower() == "references":
        ref_heading = i
    if p.style.name.startswith("Heading 1") and p.text.strip().upper().startswith("APPENDICES"):
        appx = i; break
refs = [P[i] for i in range(ref_heading+1, appx) if P[i].text.strip()]
ref_style = refs[0].style.name if refs else "Normal"
def key(t): return t.strip().lower()
for nr in NEW_REFS:
    target = None
    for rp in refs:
        if key(rp.text) > key(nr):
            target = rp; break
    new_p = OxmlElement("w:p")
    if target is not None:
        target._p.addprevious(new_p)
    else:
        P[appx]._p.addprevious(new_p)
    np = Paragraph(new_p, P[appx]._parent)
    try: np.style = ref_style
    except Exception: pass
    np.add_run(nr)
    refs.append(np)  # keep list roughly ordered for subsequent inserts
    refs.sort(key=lambda x: key(x.text))
log.append(f"added {len(NEW_REFS)} references")

# 9) update fields on open (refresh TOC + List of Tables/Figures)
se = d.settings.element
if se.find(qn("w:updateFields")) is None:
    uf = OxmlElement("w:updateFields"); uf.set(qn("w:val"), "true"); se.append(uf)
    log.append("set updateFields=true")

d.save(PATH)
print("\n".join("- " + x for x in log))
