# -*- coding: utf-8 -*-
"""Insert PSM2 Results & Deployment content into Chapter 5 of the report copy,
placed right before the CONCLUSION (Heading 1)."""
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
doc = docx.Document(PATH)

# find the CONCLUSION Heading 1 paragraph to insert before
ref = None
for p in doc.paragraphs:
    if p.style.name == "Heading 1" and "CONCLUSION" in p.text.upper():
        ref = p
        break
assert ref is not None, "CONCLUSION heading not found"


def para(text, style="Body Text"):
    return ref.insert_paragraph_before(text, style=style)


def table(rows, header=True):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    t.style = "Table Grid"
    for r in rows:
        cells = t.add_row().cells
        for i, val in enumerate(r):
            cells[i].text = str(val)
            for pp in cells[i].paragraphs:
                pp.style = doc.styles["Body Text"]
                for run in pp.runs:
                    run.font.size = docx.shared.Pt(10)
                    if header and r is rows[0]:
                        run.bold = True
    ref._p.addprevious(t._tbl)
    return t


# ---------------- Chapter 5 additions ----------------
para("Dataset Enhancement and Three-Model Comparison", style="Heading 2")
para(
    "To evaluate whether locally-sourced Malaysian data improves detection of "
    "local health misinformation, the dataset was expanded from three sources "
    "\u2014 the global CoAID corpus (400 claims), 250 confirmed Malaysian health "
    "hoaxes collected from the government fact-check portal Sebenarnya.my, and "
    "287 hand-curated bilingual claims verified against WHO, KKM and CDC guidance "
    "\u2014 giving a tagged dataset of 937 claims. Three architecturally identical "
    "multilingual BERT models were then trained on different slices of this data: "
    "M1 on CoAID only (global baseline), M2 on the local data only, and M3 on the "
    "combined set. All three were evaluated on a single shared, stratified "
    "hold-out test set of 141 claims, with class-weighted training and a "
    "no-data-leakage guarantee to keep the comparison fair."
)

para("Experiment Results", style="Heading 3")
para(
    "Table 5.1 reports the performance of the three models. Because fact-check "
    "portals mostly publish debunked (fake) claims, the data is imbalanced; "
    "macro-F1 and balanced accuracy are therefore reported alongside raw accuracy."
)
table([
    ["Model", "Accuracy", "Macro-F1", "Balanced Acc.", "Malay-only Acc."],
    ["M1 \u2013 CoAID only (global)", "53.9%", "0.533", "0.537", "17.7%"],
    ["M2 \u2013 Local only", "68.8%", "0.649", "0.648", "96.8%"],
    ["M3 \u2013 Combined", "92.9%", "0.927", "0.932", "95.2%"],
])
cap = para("Table 5.1: Comparison of the three models on the shared test set.", style="Caption")
para(
    "The global-only model (M1) achieved only 53.9% overall accuracy and, "
    "critically, just 17.7% on Malay-language claims \u2014 below random \u2014 "
    "indicating that a model trained solely on foreign data systematically fails "
    "to detect Malaysian health misinformation. Training on local data alone (M2) "
    "raised Malay accuracy to 96.8% but reduced overall performance due to a "
    "fake-skewed, smaller dataset. The combined model (M3) performed best across "
    "every metric, achieving 92.9% overall accuracy and 95.2% on Malay claims. "
    "This confirms the project hypothesis: combining global and locally-sourced "
    "Malaysian data substantially improves health-misinformation detection, "
    "raising overall accuracy from 54% to 93% and Malay-language accuracy from "
    "18% to 95%."
)

para("Confusion Matrix of the Combined Model", style="Heading 3")
para(
    "Treating FAKE as the positive class, the combined model (M3) produced the "
    "confusion matrix shown in Table 5.2."
)
table([
    ["", "Predicted FAKE", "Predicted REAL"],
    ["Actual FAKE", "TP = 77", "FN = 7"],
    ["Actual REAL", "FP = 3", "TN = 54"],
])
para("Table 5.2: Confusion matrix of the combined model (M3).", style="Caption")
para(
    "The model correctly identified 77 of 84 fake claims (recall 0.92) and "
    "wrongly flagged only 3 of 57 genuine claims (precision 0.96). The low false-"
    "positive count is important for user trust, as incorrectly flagging true "
    "health information would undermine confidence in the system."
)

para("Public Deployment via WhatsApp Business Cloud API", style="Heading 2")
para(
    "During PSM1 the system was deployed through the self-hosted Evolution API. "
    "However, WhatsApp's Linked Identifier (LID) privacy masking prevented the "
    "bot from replying to messages sent by users other than the account owner, "
    "which blocked genuine public use. In PSM2 this limitation was resolved by "
    "migrating to the official WhatsApp Business Cloud API."
)
para(
    "A Meta business portfolio and WhatsApp application were created, a webhook "
    "was configured to route incoming messages to the FastAPI backend, and a "
    "permanent access token was generated for stable operation. The migration was "
    "verified end-to-end: a health claim sent from a separate phone was received "
    "through the Cloud API webhook, classified by the combined model, matched "
    "against the evidence database, and answered with a verdict, Truth Score and "
    "supporting evidence \u2014 all confirmed in the server logs. With the Cloud "
    "API, any member of the public can now message the bot and receive a reply, "
    "resolving the core deployment limitation identified in PSM1."
)

doc.save(PATH)
print("Chapter 5 PSM2 content inserted before CONCLUSION.")
