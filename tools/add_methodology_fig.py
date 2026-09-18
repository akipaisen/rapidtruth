# -*- coding: utf-8 -*-
import docx
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
IMG = r"C:\Users\Admin\Documents\RapidTruth\diagrams\fig_methodology.png"

doc = docx.Document(PATH)

anchor = None
for p in doc.paragraphs:
    if p.text.strip().startswith("The development of RapidTruth adopts the Agile"):
        anchor = p
        break

if anchor is None:
    print("! methodology intro paragraph not found")
else:
    img_p = doc.add_paragraph(); img_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    img_p.add_run().add_picture(IMG, width=Inches(5.3))
    cap = doc.add_paragraph(style='Caption'); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.add_run("Figure 2.9: RapidTruth Agile Development Methodology")
    anchor._p.addnext(img_p._p)
    img_p._p.addnext(cap._p)
    doc.save(PATH)
    print("Inserted Figure 2.9. Inline images now:", len(doc.inline_shapes))
