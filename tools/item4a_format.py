# -*- coding: utf-8 -*-
"""Item 4a: chapters start new page; table headers bold+shaded; repeat header rows."""
import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)
HDR_FILL="D9D9D9"  # light grey — prints fine in B&W

# --- 1. every Heading 1 (chapter / front-matter section) starts on a new page ---
n_pb=0
for p in d.paragraphs:
    if p.style.name.startswith("Heading 1") and p.text.strip():
        p.paragraph_format.page_break_before=True
        n_pb+=1

# --- 2 & 3. table header row: bold + shaded + repeat-on-each-page ---
def shade(cell,color):
    tcPr=cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")): tcPr.remove(old)
    shd=OxmlElement("w:shd"); shd.set(qn("w:val"),"clear")
    shd.set(qn("w:color"),"auto"); shd.set(qn("w:fill"),color); tcPr.append(shd)

n_tbl=0
for t in d.tables:
    if not t.rows: continue
    hdr=t.rows[0]
    # repeat header on each page
    trPr=hdr._tr.get_or_add_trPr()
    if trPr.find(qn("w:tblHeader")) is None:
        th=OxmlElement("w:tblHeader"); th.set(qn("w:val"),"true"); trPr.append(th)
    # bold + shade each header cell
    for c in hdr.cells:
        shade(c,HDR_FILL)
        for para in c.paragraphs:
            if not para.runs and para.text:
                para.add_run("")
            for r in para.runs:
                r.font.bold=True
    n_tbl+=1

d.save(PATH)
print(f"page-break-before set on {n_pb} Heading-1 sections; formatted {n_tbl} table headers")
