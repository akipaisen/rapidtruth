# -*- coding: utf-8 -*-
"""Move every 'Table X.Y:' caption to ABOVE its table (per supervisor feedback)."""
import docx
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d = docx.Document(PATH)

def is_tbl(el): return el is not None and el.tag == qn("w:tbl")
def is_p(el):   return el is not None and el.tag == qn("w:p")
def p_text(el): return "".join((t.text or "") for t in el.iter(qn("w:t")))

def nearest(el, forward):
    sib = el.getnext() if forward else el.getprevious()
    while sib is not None:
        if is_tbl(sib): return sib
        if is_p(sib) and p_text(sib).strip(): return sib
        sib = sib.getnext() if forward else sib.getprevious()
    return None

# collect caption paragraphs for tables
caps = [p for p in d.paragraphs
        if p.style.name == "Caption" and p.text.strip().lower().startswith("table ")]

moved, already = 0, 0
for p in caps:
    el = p._p
    fwd = nearest(el, True)
    bwd = nearest(el, False)
    if is_tbl(fwd):
        already += 1            # caption already sits above its table
        continue
    if is_tbl(bwd):
        bwd.addprevious(el)     # move caption to just before the table
        moved += 1

print(f"table captions: {len(caps)} | moved above: {moved} | already above: {already}")
d.save(PATH)
