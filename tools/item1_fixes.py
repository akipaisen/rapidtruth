# -*- coding: utf-8 -*-
"""Item 1: delete old PSM1 validation Table 5.1 (+2 paras) and fix all '95%' strays."""
import docx
PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d = docx.Document(PATH)
P = d.paragraphs
log = []

def set_text(p, text):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    p.add_run(text)

def find(pred):
    return next((p for p in d.paragraphs if pred(p.text.strip())), None)

# --- delete the old validation table (header: Class | Precision | Recall | F1-score | Support) ---
for t in list(d.tables):
    hdr = [c.text.strip().lower() for c in t.rows[0].cells]
    if hdr[:3] == ["class", "precision", "recall"] and "support" in hdr:
        t._tbl.getparent().remove(t._tbl)
        log.append("deleted old validation table")
        break

# --- delete its caption + discussion paragraph ---
cap = find(lambda s: s.startswith("Table") and "Validation Set" in s and "table of figures" not in s)
# caption is style Caption
for p in d.paragraphs:
    if p.style.name == "Caption" and "Validation Set" in p.text:
        p._p.getparent().remove(p._p); log.append("deleted validation caption"); break
disc = find(lambda s: s.startswith("The balanced precision and recall across both classes"))
if disc:
    disc._p.getparent().remove(disc._p); log.append("deleted validation discussion para")

# --- fix the split paragraph that referenced the deleted table ---
sp = find(lambda s: s.startswith("The models were trained on the enhanced 937-claim dataset"))
if sp:
    txt = sp.text.replace(
        " Per-class classification performance is summarised in Table 5.1.",
        ", where the per-model results are reported.")
    # the sentence ends '...defined in Section 5.6, where the per-model results are reported.'
    txt = txt.replace("defined in Section 5.6, where the per-model results are reported.",
                      "defined in Section 5.6, where the per-model results are reported.")
    set_text(sp, txt); log.append("fixed split-para table ref")

# --- Abstract: 95% -> macro-F1/balanced acc; Evolution API -> Cloud API ---
ab = find(lambda s: s.startswith("The rapid dissemination of digital health information"))
if ab:
    t = ab.text
    t = t.replace(
        "achieves approximately 95% classification accuracy on the held-out test set",
        "achieves a macro-F1 of 0.927 and a balanced accuracy of 0.932 (92.9% overall accuracy) on the held-out test set")
    t = t.replace("delivered to users through the Evolution API WhatsApp gateway",
                  "delivered to users through the official WhatsApp Business Cloud API")
    set_text(ab, t); log.append("fixed abstract 95% + Cloud API")

# --- Ch5 Summary 95% ---
s5 = find(lambda s: s.startswith("This chapter reported the evaluation of the AI techniques"))
if s5:
    set_text(s5, s5.text.replace(
        "(approximately 95% accuracy)",
        "(92.9% accuracy, macro-F1 0.927 and balanced accuracy 0.932 for the combined model)"))
    log.append("fixed Ch5 summary 95%")

# --- Conclusion strengths 95% ---
st = find(lambda s: s.startswith("RapidTruth demonstrates several clear strengths"))
if st:
    set_text(st, st.text.replace(
        "The fine-tuned BERT model achieved approximately 95% accuracy",
        "The combined fine-tuned BERT model (M3) achieved 92.9% accuracy, with a macro-F1 of 0.927 and a balanced accuracy of 0.932"))
    log.append("fixed conclusion strengths 95%")

d.save(PATH)
print("\n".join("- " + x for x in log))
