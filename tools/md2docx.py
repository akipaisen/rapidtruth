# -*- coding: utf-8 -*-
"""Compact Markdown -> DOCX (python-docx). Handles # ## ### headings,
| tables |, **bold**, *italic*, paragraphs, --- rules."""
import re, sys
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

INP, OUT = sys.argv[1], sys.argv[2]
doc = docx.Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = docx.shared.Inches(0.8)
    s.left_margin = s.right_margin = docx.shared.Inches(0.9)


def add_runs(p, text):
    # split on **bold** and *italic*
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not tok:
            continue
        if tok.startswith("**"):
            p.add_run(tok[2:-2]).bold = True
        elif tok.startswith("*"):
            p.add_run(tok[1:-1]).italic = True
        else:
            p.add_run(tok)


def table(rows):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    t.style = "Table Grid"
    for ri, r in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(r):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]
            run = pp.add_run(val.replace("**", ""))
            run.font.size = Pt(9)
            if ri == 0 or "**" in val:
                run.bold = True


lines = open(INP, encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    ln = lines[i]
    if re.match(r"^\|", ln) and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|", lines[i + 1]):
        rows = []
        parse = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
        rows.append(parse(ln)); i += 2
        while i < len(lines) and lines[i].strip().startswith("|"):
            rows.append(parse(lines[i])); i += 1
        table(rows); doc.add_paragraph(); continue
    m1 = re.match(r"^#\s+(.*)", ln)
    m2 = re.match(r"^##\s+(.*)", ln)
    m3 = re.match(r"^###\s+(.*)", ln)
    if m2:
        doc.add_heading(m2.group(1), level=1)
    elif m3:
        doc.add_heading(m3.group(1), level=2)
    elif m1:
        p = doc.add_paragraph(); r = p.add_run(m1.group(1)); r.bold = True; r.font.size = Pt(15)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif re.match(r"^---+\s*$", ln):
        pass
    elif ln.strip() == "":
        pass
    else:
        p = doc.add_paragraph(); add_runs(p, ln)
    i += 1

doc.save(OUT)
print("Wrote", OUT)
