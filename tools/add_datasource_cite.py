# -*- coding: utf-8 -*-
"""Add a data-source citation (Google Sheets URL) to the User Acceptance Study section."""
import docx
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.opc.constants import RELATIONSHIP_TYPE as RT

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
URL = "https://docs.google.com/spreadsheets/d/1Wh7aG8KiGz_DteesU56TuiJ9v4AYvddztynVF7s-d94/edit?resourcekey=&gid=580669170#gid=580669170"

d = docx.Document(PATH)

# find the intro paragraph of the pilot section
intro = None
for p in d.paragraphs:
    if p.text.strip().startswith("To complement the offline model evaluation"):
        intro = p
        break
if intro is None:
    raise SystemExit("intro paragraph not found")

def add_hyperlink(par, url, text):
    part = par.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    hyp = OxmlElement("w:hyperlink"); hyp.set(qn("r:id"), r_id)
    r = OxmlElement("w:r"); rPr = OxmlElement("w:rPr")
    col = OxmlElement("w:color"); col.set(qn("w:val"), "0563C1"); rPr.append(col)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rPr.append(u)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "20"); rPr.append(sz)
    r.append(rPr)
    t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t)
    hyp.append(r); par._p.append(hyp)

# build the citation paragraph and place it right after the intro
new_p = OxmlElement("w:p")
intro._p.addnext(new_p)
cite = Paragraph(new_p, intro._parent)
try: cite.style = "Body Text"
except Exception: pass
run = cite.add_run("The complete set of anonymised participant responses is available in the "
                   "study\u2019s Google Forms response spreadsheet: ")
run.italic = True
run.font.size = Pt(10)
add_hyperlink(cite, URL, "Google Sheets \u2014 RapidTruth User Study responses")
tail = cite.add_run(" (accessed 13 September 2026).")
tail.italic = True
tail.font.size = Pt(10)

d.save(PATH)
print("citation added")
