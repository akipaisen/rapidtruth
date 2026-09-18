# -*- coding: utf-8 -*-
"""Fix IEEE front-matter layout: nextPage->continuous section break, author
section 3->1 column, remove empty placeholder lines, center author."""
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

SRC = r"C:\Users\Admin\Documents\RapidTruth\RapidTruth_IEEE_Paper.docx"
P = r"C:\Users\Admin\Documents\RapidTruth\RapidTruth_IEEE_Paper_v2.docx"
d = docx.Document(SRC)
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def set_sect_type_continuous(sect):
    t = sect.find(W + "type")
    if t is None:
        t = OxmlElement("w:type")
        # type must precede pgSz/pgMar/cols; insert before the first of those
        anchor = None
        for tag in ("pgSz", "pgMar", "cols"):
            anchor = sect.find(W + tag)
            if anchor is not None:
                break
        if anchor is not None:
            anchor.addprevious(t)
        else:
            sect.insert(0, t)
    t.set(qn("w:val"), "continuous")


def set_cols(sect, num):
    c = sect.find(W + "cols")
    if c is not None:
        c.set(qn("w:num"), str(num))
        # single column shouldn't advertise a space/line
        for a in (qn("w:space"), qn("w:sep")):
            if c.get(a):
                del c.attrib[a]


# 1. fix section breaks in the front matter (first ~14 paras)
for i, p in enumerate(d.paragraphs[:14]):
    ppr = p._p.find(W + "pPr")
    sect = ppr.find(W + "sectPr") if ppr is not None else None
    if sect is None:
        continue
    c = sect.find(W + "cols")
    num = c.get(W + "num") if c is not None else "1"
    # the title-section break was nextPage -> make continuous
    set_sect_type_continuous(sect)
    # author/spacer sections were 3-col -> make 1-col
    if num == "3":
        set_cols(sect, 1)

# 2. delete empty placeholder paragraphs (empty Author lines + empty Normal
#    spacers) that do NOT carry a section break
author_seen = False
to_remove = []
for p in d.paragraphs[:16]:
    ppr = p._p.find(W + "pPr")
    has_sect = ppr is not None and ppr.find(W + "sectPr") is not None
    txt = p.text.strip()
    if p.style.name == "Author":
        if txt and not author_seen:
            author_seen = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER   # center the real author
        elif not txt and not has_sect:
            to_remove.append(p)
    elif p.style.name == "Normal" and not txt and not has_sect:
        to_remove.append(p)
for p in to_remove:
    p._p.getparent().remove(p._p)

d.save(P)
print(f"Fixed front matter: removed {len(to_remove)} empty paragraphs, "
      "continuous breaks, author 1-column.")
