# -*- coding: utf-8 -*-
"""Replace the existing Gantt image (Figure 2.9) with the new Agile Gantt, in place."""
import docx
from docx.shared import Inches
from docx.oxml.ns import qn
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
GANTT=r"C:\Users\Admin\Documents\RapidTruth\diagrams\gantt.png"
d=docx.Document(PATH)

# 1) find the Gantt caption paragraph
cap=None
paras=d.paragraphs
for i,p in enumerate(paras):
    if p.style.name=="Caption" and "Project Schedule" in p.text:
        cap=(i,p); break
if cap is None: raise SystemExit("Gantt caption not found")

# 2) find nearest preceding blip (the Gantt image) and its r:embed
old_embed_attr=qn("r:embed")
old_blip=None
for j in range(cap[0]-1, max(cap[0]-6,-1), -1):
    blips=paras[j]._p.findall(".//"+qn("a:blip"))
    if blips:
        old_blip=blips[-1]; break
if old_blip is None:
    # caption may be ABOVE image now; search forward too
    for j in range(cap[0], min(cap[0]+6,len(paras))):
        blips=paras[j]._p.findall(".//"+qn("a:blip"))
        if blips: old_blip=blips[0]; break
if old_blip is None: raise SystemExit("Gantt image blip not found")

# 3) add new image via temp paragraph to create the image relationship, grab its rId
tmp=d.add_paragraph(); shape=tmp.add_run().add_picture(GANTT, width=Inches(6.2))
new_rId=shape._inline.graphic.graphicData.pic.blipFill.blip.get(qn("r:embed"))

# 4) point the OLD blip to the NEW image, then remove temp paragraph
old_blip.set(qn("r:embed"), new_rId)
tmp._p.getparent().remove(tmp._p)

d.save(PATH)
print("Gantt image swapped in place; new rId", new_rId)
