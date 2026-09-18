# -*- coding: utf-8 -*-
"""Item 4: convert hardcoded 'Table N.M:'/'Figure N.M:' captions to SEQ fields
so they auto-number by position and appear in the List of Tables/Figures."""
import re, docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)
XMLSPACE="{http://www.w3.org/XML/1998/namespace}space"

def run_text(txt):
    r=OxmlElement("w:r"); t=OxmlElement("w:t"); t.set(XMLSPACE,"preserve"); t.text=txt; r.append(t); return r
def fld(instr):
    fs=OxmlElement("w:fldSimple"); fs.set(qn("w:instr"),instr)
    r=OxmlElement("w:r"); t=OxmlElement("w:t"); t.text="1"; r.append(t); fs.append(r); return fs

pat=re.compile(r"^(Table|Figure)\s+\d+\.\d+\s*:(.*)$", re.S)
n=0
for p in d.paragraphs:
    if p.style.name!="Caption": continue
    m=pat.match(p.text.strip())
    if not m: continue
    typ, rest = m.group(1), m.group(2)  # rest = text after ':'
    el=p._p
    # remove everything except pPr
    for ch in list(el):
        if ch.tag!=qn("w:pPr"):
            el.remove(ch)
    el.append(run_text(typ+" "))
    el.append(fld(" STYLEREF 1 \\s "))
    el.append(run_text("."))
    el.append(fld(" SEQ "+typ+" \\* ARABIC \\s 1 "))
    el.append(run_text(":"+rest))
    n+=1

d.save(PATH)
print(f"converted {n} hardcoded captions to SEQ fields")
