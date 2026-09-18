# -*- coding: utf-8 -*-
import docx
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
d = docx.Document(PATH)

for i, p in enumerate(d.paragraphs):
    t = p.text
    if "RapidTruth System Architecture" in t or "RapidTruth Process Flow" in t:
        print(f"\n=== paragraph {i}: '{t.strip()[:60]}' (style={p.style.name}) ===")
        for j in range(max(0, i-3), min(len(d.paragraphs), i+2)):
            pj = d.paragraphs[j]
            has_pic = bool(pj._p.findall('.//' + qn('a:blip')))
            print(f"  [{j}] pic={has_pic} style={pj.style.name} text={pj.text[:55]!r}")
