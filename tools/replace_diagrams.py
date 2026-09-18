# -*- coding: utf-8 -*-
"""Replace the embedded Fig 4.1 (architecture) and Fig 4.2 (process flow) images
in the CHAPTER 4 BODY with the freshly redrawn, cleaner versions. Matches on the
Caption-style paragraph text (captions are STYLEREF+SEQ fields, so cached text
reads 'Figure .: <description>' until fields are updated in Word) and replaces
the picture paragraph immediately preceding it."""
import docx
from docx.shared import Inches
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
DIAG = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
doc = docx.Document(PATH)

TARGETS = {
    "RapidTruth System Architecture": (DIAG + r"\fig_rapidtruth_arch.png", 6.0),
    "RapidTruth Process Flow": (DIAG + r"\fig_rapidtruth_flow.png", 4.6),
}


def has_pic(p):
    return bool(p._p.findall('.//' + qn('a:blip')))


paras = doc.paragraphs
replaced = []
for i, p in enumerate(paras):
    if p.style.name != 'Caption':
        continue
    text = p.text.strip()
    for key, (imgpath, width) in TARGETS.items():
        if key in text and i > 0 and has_pic(paras[i - 1]):
            img_p = paras[i - 1]
            for r in list(img_p.runs):
                r._element.getparent().remove(r._element)
            run = img_p.add_run()
            run.add_picture(imgpath, width=Inches(width))
            replaced.append((i, key))

doc.save(PATH)
print("Replaced images at paragraph indices:", replaced)
