# -*- coding: utf-8 -*-
"""Write correct cached numbers into every Table/Figure caption's STYLEREF+SEQ fields,
so they display correctly (LibreOffice/Word before F9) and Word recomputes to the same."""
import docx
from docx.oxml.ns import qn
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)
CH={'INTRODUCTION':1,'LITERATURE REVIEW':2,'REQUIREMENT ANALYSIS':3,'DESIGN':4,'RESULTS AND DISCUSSION':5,'CONCLUSION':6}

def set_fld_cache(fld, value):
    # ensure a single run with w:t = value inside the fldSimple
    for r in fld.findall(qn("w:r")): fld.remove(r)
    r=fld.makeelement(qn("w:r"),{}); t=fld.makeelement(qn("w:t"),{}); t.text=value
    r.append(t); fld.append(r)

cur=0; tct={}; fct={}; n=0
for p in d.paragraphs:
    st=p.style.name; txt=p.text.strip(); up=txt.upper()
    if st.startswith("Heading 1"):
        for k,v in CH.items():
            if up.startswith(k[:12]): cur=v
    if st!="Caption": continue
    is_tbl = txt.startswith("Table"); is_fig = txt.startswith("Figure")
    if not (is_tbl or is_fig): continue
    if is_tbl:
        tct[cur]=tct.get(cur,0)+1; seq=tct[cur]
    else:
        fct[cur]=fct.get(cur,0)+1; seq=fct[cur]
    flds=p._p.findall(qn("w:fldSimple"))
    for f in flds:
        instr=f.get(qn("w:instr")) or ""
        if "STYLEREF" in instr: set_fld_cache(f, str(cur))
        elif "SEQ" in instr:    set_fld_cache(f, str(seq))
    if flds: n+=1

d.save(PATH)
print(f"cached correct numbers on {n} captions")
