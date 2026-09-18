# -*- coding: utf-8 -*-
import docx
from docx.oxml.ns import qn

path = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
d = docx.Document(path)
body = d.element.body

def has_sectpr(el):
    if el.tag != qn('w:p'): return False
    pPr = el.find(qn('w:pPr'))
    return pPr is not None and pPr.find(qn('w:sectPr')) is not None

# 1. Check for any remaining Llama / Groq references
print("=== LLAMA / GROQ CHECK ===")
found = False
for i, p in enumerate(d.paragraphs):
    low = p.text.lower()
    if 'llama' in low or 'groq' in low:
        print(f"  STILL PRESENT [{i}]: {p.text[:90]}")
        found = True
if not found:
    print("  OK - no Llama/Groq references remain")

# 2. Count section-break paragraphs (should be same as original ~13)
sect_count = sum(1 for el in body if has_sectpr(el))
print(f"\n=== SECTION BREAKS: {sect_count} (original had 13) ===")

# 3. Dump chapter structure (Heading 1 + Heading 2/3 under chapters 3-6)
print("\n=== CHAPTER STRUCTURE (body headings) ===")
in_body = False
for p in d.paragraphs:
    s = p.style.name
    t = p.text.strip()
    if s == 'Heading 1' and t.upper() in ('INTRODUCTION','REQUIREMENT ANALYSIS','DESIGN',
        'RESULTS AND DISCUSSION','CONCLUSION','REFERENCES','APPENDICES',
        'LITERATURE REVIEW AND PROJECT METHODOLOGY'):
        in_body = True
        print(f"\nH1: {t}")
    elif in_body and s == 'Heading 2':
        print(f"   H2: {t}")
    elif in_body and s == 'Heading 3':
        print(f"      H3: {t}")

# 4. List tables with first row
print("\n=== TABLES ===")
for ti, t in enumerate(d.tables):
    hdr = " | ".join(c.text.strip()[:22] for c in t.rows[0].cells)
    print(f"  Table {ti}: {len(t.rows)}x{len(t.columns)} :: {hdr}")
