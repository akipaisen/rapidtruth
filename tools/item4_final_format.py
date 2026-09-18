# -*- coding: utf-8 -*-
"""Item 4 finish: thin black figure borders, pseudocode indentation (monospace),
3-decimal consistency in-text, and cap oversized figures to fit the margin."""
import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)
XMLSPACE="{http://www.w3.org/XML/1998/namespace}space"
log=[]

# ---- A) thin black border on every figure + cap width to 6.0in ----
nb=nc=0
for s in d.inline_shapes:
    pic=s._inline.graphic.graphicData.pic
    spPr=pic.find(qn("pic:spPr"))
    if spPr is not None and spPr.find(qn("a:ln")) is None:
        ln=OxmlElement("a:ln"); ln.set("w","6350")  # 0.5pt
        sf=OxmlElement("a:solidFill"); clr=OxmlElement("a:srgbClr"); clr.set("val","000000")
        sf.append(clr); ln.append(sf); spPr.append(ln); nb+=1
    try:
        if s.width>Inches(6.0):
            ratio=Inches(6.0)/s.width; h=int(s.height*ratio)
            s.width=Inches(6.0); s.height=h; nc+=1
    except Exception: pass
log.append(f"borders on {nb} figures; capped {nc} oversized")

# ---- B) 3-decimal consistency in-text ----
def repl(pred, pairs):
    for p in d.paragraphs:
        if p.style.name=="Caption": continue
        if pred(p.text):
            t=p.text
            for a,b in pairs: t=t.replace(a,b)
            if t!=p.text:
                for r in list(p.runs): r._element.getparent().remove(r._element)
                p.add_run(t); return True
    return False
if repl(lambda s:"confounded by both language" in s,
        [("(0.53 \u2192 0.93)","(0.533 \u2192 0.927)"),("(0.54 \u2192 0.93)","(0.537 \u2192 0.932)")]):
    log.append("caveat decimals -> 3dp")
if repl(lambda s:"raises overall accuracy from 53.9% to 92.9% (macro-F1 0.53 to 0.93)" in s,
        [("macro-F1 0.53 to 0.93","macro-F1 0.533 to 0.927")]):
    log.append("contribution macro-F1 -> 3dp")

# ---- C) pseudocode: monospace + preserved indentation ----
LINES=["tokens = tokenizer(text)",
       "logits = bert(tokens)",
       "p_fake, p_real = softmax(logits)",
       "truth_score = p_real * 100",
       "if   p_real >= 0.6:  verdict = REAL",
       "elif p_fake >= 0.6:  verdict = FAKE",
       "else:                verdict = UNCERTAIN"]
for p in d.paragraphs:
    if "truth_score = p_real" in p.text:
        for r in list(p.runs): r._element.getparent().remove(r._element)
        p.alignment=AL.LEFT
        p.paragraph_format.left_indent=Pt(24)
        for idx,line in enumerate(LINES):
            r=p.add_run(line); r.font.name="Consolas"; r.font.size=Pt(9)
            r._element.rPr.rFonts.set(qn("w:cs"),"Consolas")
            for t in r._element.findall(qn("w:t")): t.set(XMLSPACE,"preserve")
            if idx<len(LINES)-1: p.add_run().add_break(WD_BREAK.LINE)
        log.append("pseudocode reformatted (Consolas, indented)")
        break

d.save(PATH)
print("\n".join("- "+x for x in log))
