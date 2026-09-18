# -*- coding: utf-8 -*-
"""Item 2: move PSM2 blocks that sit AFTER a chapter Summary to their proper place,
so Summary is always the last subsection of its chapter."""
import docx
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d = docx.Document(PATH)
body = d.element.body

# element -> (style name, text) maps (persist across moves; same element objects)
STYLE, TEXT = {}, {}
def refresh_maps():
    STYLE.clear(); TEXT.clear()
    for p in d.paragraphs:
        STYLE[p._p] = p.style.name
        TEXT[p._p] = p.text.strip()
refresh_maps()

def kids():
    return list(body)

def is_p(el): return el.tag == qn("w:p")
def h1(el): return is_p(el) and STYLE.get(el, "").startswith("Heading 1")
def h2(el): return is_p(el) and STYLE.get(el, "").startswith("Heading 2")
def txt(el): return TEXT.get(el, "")

def idx_where(children, pred, start=0):
    for i in range(start, len(children)):
        if pred(children[i]): return i
    return -1

def move_block(start_text, target_summary_chapter_h1, log):
    """Move the block starting at H2==start_text (until next H1) to just before the
    'Summary' H2 located inside the chapter whose H1 text == target_summary_chapter_h1."""
    ch = kids()
    s = idx_where(ch, lambda e: h2(e) and txt(e) == start_text)
    if s < 0:
        log.append(f"!! start not found: {start_text}"); return
    e = idx_where(ch, lambda e: h1(e), s + 1)
    if e < 0: e = len(ch)
    block = ch[s:e]
    # locate destination chapter H1, then its Summary H2 before the next H1
    c0 = idx_where(ch, lambda x: h1(x) and txt(x).upper() == target_summary_chapter_h1.upper())
    if c0 < 0:
        log.append(f"!! chapter not found: {target_summary_chapter_h1}"); return
    c1 = idx_where(ch, lambda x: h1(x), c0 + 1)
    if c1 < 0: c1 = len(ch)
    summ = -1
    for i in range(c0 + 1, c1):
        if h2(ch[i]) and txt(ch[i]).lower() == "summary":
            summ = i; break
    if summ < 0:
        log.append(f"!! Summary not found in {target_summary_chapter_h1}"); return
    target_el = ch[summ]
    for el in block:
        target_el.addprevious(el)
    log.append(f"moved '{start_text[:45]}' -> before Summary of {target_summary_chapter_h1}")

log = []
# 1. Ch2 trailing dataset block -> into Ch3 (Requirement Analysis), before its Summary
move_block("Dataset Construction (PSM2 Enhancement)", "REQUIREMENT ANALYSIS", log)
# 2. Ch4 trailing message-flow block -> before Ch4 (Design) Summary
move_block("System Message-Handling Flow (PSM2)", "DESIGN", log)
# 3. Ch5 trailing blocks (three consecutive) -> before Ch5 Summary
move_block("Dataset Enhancement and Three-Model Comparison", "RESULTS AND DISCUSSION", log)

d.save(PATH)
print("\n".join(log))
