# -*- coding: utf-8 -*-
"""Collapse the stacked empty section breaks in the IEEE front matter into a
single continuous 1-column -> 2-column transition (fixes Word page-1 gap)."""
import docx

SRC = r"C:\Users\Admin\Documents\RapidTruth\RapidTruth_IEEE_Paper.docx"
OUT = r"C:\Users\Admin\Documents\RapidTruth\_ieee_tmp.docx"
d = docx.Document(SRC)
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def sectpr(p):
    ppr = p._p.find(W + "pPr")
    return ppr.find(W + "sectPr") if ppr is not None else None


# find the Abstract paragraph — everything before it is front matter
abstract_idx = next(i for i, p in enumerate(d.paragraphs) if p.style.name == "Abstract")

# collect empty paragraphs (no text) that carry a section break, before Abstract
empty_breaks = [p for p in d.paragraphs[:abstract_idx]
                if not p.text.strip() and sectpr(p) is not None]

# keep only the LAST one (the single transition before the abstract); delete the rest
for p in empty_breaks[:-1]:
    p._p.getparent().remove(p._p)

# also delete any remaining fully-empty paragraphs (no text, no sectPr) in front matter
for p in list(d.paragraphs[:abstract_idx]):
    if not p.text.strip() and sectpr(p) is None:
        p._p.getparent().remove(p._p)

d.save(OUT)
print(f"Consolidated: kept 1 transition break, removed {len(empty_breaks)-1} stacked breaks.")
