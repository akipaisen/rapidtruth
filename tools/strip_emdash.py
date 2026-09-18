# -*- coding: utf-8 -*-
"""Remove em dashes (—) from the report, replacing with natural punctuation.
Skips TOC entries (they regenerate from headings on field update)."""
import docx
PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
d = docx.Document(PATH)
EM = "—"


def fix(t):
    if "AIFA" in t and "Chatbot" in t:
        return t.replace(" " + EM + " ", ": ")
    # parenthetical pairs -> parentheses
    t = t.replace("components " + EM + " BERT, RAG, and FAISS " + EM + " inherently",
                  "components (BERT, RAG, and FAISS) inherently")
    t = t.replace("platforms " + EM + " Sebenarnya.my, AIFA, BeritaDebunked, and MyCheck Malaysia " + EM + " collectively",
                  "platforms (Sebenarnya.my, AIFA, BeritaDebunked, and MyCheck Malaysia) collectively")
    t = t.replace("test cases " + EM + " including", "test cases, including")
    t = t.replace("borderline claims " + EM + " in both", "borderline claims, in both")
    # catch-all
    t = t.replace(" " + EM + " ", ", ").replace(EM, ", ")
    return t


def set_text(p, text):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    p.add_run(text)


changed = 0
# body paragraphs
for p in d.paragraphs:
    if EM in p.text and not p.style.name.startswith("toc"):
        set_text(p, fix(p.text)); changed += 1
# table cells
for t in d.tables:
    for row in t.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                if EM in p.text:
                    set_text(p, fix(p.text)); changed += 1

d.save(PATH)
# verify none remain (outside toc)
left = sum(1 for p in d.paragraphs if EM in p.text and not p.style.name.startswith("toc"))
print(f"paragraphs/cells fixed: {changed} | em dashes remaining (non-TOC): {left}")
