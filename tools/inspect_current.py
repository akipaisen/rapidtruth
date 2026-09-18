# -*- coding: utf-8 -*-
import docx
from docx.oxml.ns import qn
d = docx.Document(r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx")

def has_sect(el):
    if el.tag != qn('w:p'): return False
    pPr = el.find(qn('w:pPr'))
    return pPr is not None and pPr.find(qn('w:sectPr')) is not None

body = d.element.body
print("=== BODY: headings, section breaks, captions (body only) ===")
started = False
for el in body:
    if el.tag == qn('w:p'):
        pPr = el.find(qn('w:pPr')); style="";
        if pPr is not None:
            ps = pPr.find(qn('w:pStyle'))
            if ps is not None: style = ps.get(qn('w:val'))
        text = "".join(t.text or "" for t in el.iter(qn('w:t')))
        if style == 'Heading1' and text.strip().upper() == 'INTRODUCTION':
            started = True
        if not started:
            continue
        flag = " [SECT]" if has_sect(el) else ""
        if style in ('Heading1','Heading2','Heading3') or flag or text.strip().startswith(('Figure','Table')):
            print(f"<{style}>{flag} {text.strip()[:70]}")
    elif el.tag == qn('w:tbl') and started:
        first = "".join(t.text or "" for t in el.iter(qn('w:t')))[:30]
        print(f"<TABLE> {first}")
