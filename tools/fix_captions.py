# -*- coding: utf-8 -*-
"""Convert plain-text captions ('Figure 2.1: ...', 'Table 3.1: ...') into real
Word caption fields using STYLEREF (chapter no.) + SEQ (figure/table no.), so the
List of Figures and List of Tables auto-populate on field update (F9).
Chapter.number format is preserved to match in-text references."""
import re
import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
doc = docx.Document(PATH)

CAP_RE = re.compile(r"^(Figure|Table)\s+(\d+)\.(\d+):\s*(.*)$")


def clear_runs(p):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)


def add_text_run(p, text):
    r = p.add_run(text)
    return r


def add_field(p, instr, cached):
    """Append a complex field: begin / instrText / separate / cached / end."""
    def mk_run():
        r = OxmlElement('w:r'); p._p.append(r); return r
    r = mk_run(); fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'begin'); r.append(fc)
    r = mk_run(); it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr; r.append(it)
    r = mk_run(); fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'separate'); r.append(fc)
    r = mk_run(); t = OxmlElement('w:t'); t.text = cached; r.append(t)
    r = mk_run(); fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'end'); r.append(fc)


converted = 0
for p in doc.paragraphs:
    if p.style.name != 'Caption':
        continue
    m = CAP_RE.match(p.text.strip())
    if not m:
        continue
    label, chap, num, desc = m.group(1), m.group(2), m.group(3), m.group(4)
    clear_runs(p)
    add_text_run(p, label + " ")
    add_field(p, " STYLEREF 1 \\s ", chap)          # chapter number
    add_text_run(p, ".")
    add_field(p, " SEQ " + label + " \\* ARABIC \\s 1 ", num)  # fig/table no., resets per chapter
    add_text_run(p, ": " + desc)
    converted += 1

doc.save(PATH)
print("Converted", converted, "captions to caption fields (STYLEREF + SEQ).")
