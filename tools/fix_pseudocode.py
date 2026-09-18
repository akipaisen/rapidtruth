# -*- coding: utf-8 -*-
"""Reformat the AI-component pseudo-code as a left-aligned monospace code block
(it was justified Body Text 2, which stretched the spacing across the page)."""
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
doc = docx.Document(PATH)

CODE_LINES = [
    "tokens = tokenizer(text)",
    "logits = bert(tokens)",
    "p_fake, p_real = softmax(logits)",
    "truth_score = p_real * 100",
    "if   p_real >= 0.6:  verdict = REAL",
    "elif p_fake >= 0.6:  verdict = FAKE",
    "else:                verdict = UNCERTAIN",
]

target = None
for p in doc.paragraphs:
    if "tokenizer(text)" in p.text and "UNCERTAIN" in p.text:
        target = p
        break

if target is None:
    print("! pseudo-code paragraph not found")
else:
    # clear existing runs
    for r in list(target.runs):
        r._element.getparent().remove(r._element)
    # left align, no justification
    target.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = target.paragraph_format
    pf.left_indent = Pt(24)
    pf.line_spacing = 1.0
    # add monospace lines with real line breaks
    for i, line in enumerate(CODE_LINES):
        run = target.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(10)
        if i < len(CODE_LINES) - 1:
            run.add_break()
    doc.save(PATH)
    print("Reformatted pseudo-code as monospace code block.")
