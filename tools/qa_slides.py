# -*- coding: utf-8 -*-
import re
from pptx import Presentation
from pptx.util import Emu

prs = Presentation(r"C:\Users\Admin\Documents\RapidTruth\RapidTruth_Slides.pptx")
SW, SH = prs.slide_width, prs.slide_height
print(f"Slides: {len(prs.slides)} | size {Emu(SW).inches:.2f}x{Emu(SH).inches:.2f} in\n")
ph = re.compile(r"\bx{3,}\b|lorem|ipsum|\bTODO|\[insert", re.I)
for i, sl in enumerate(prs.slides, 1):
    texts = []
    issues = []
    for sh in sl.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t:
                texts.append(t.replace("\n", " / "))
                if ph.search(t):
                    issues.append("PLACEHOLDER: " + t[:30])
        # bounds check
        try:
            if sh.left is not None and sh.top is not None and sh.width and sh.height:
                if sh.left < 0 or sh.top < 0 or sh.left + sh.width > SW + 9144 or sh.top + sh.height > SH + 9144:
                    issues.append(f"OUT-OF-BOUNDS: {(sh.text_frame.text[:25] if sh.has_text_frame else sh.shape_type)}")
        except Exception:
            pass
    head = texts[0][:60] if texts else "(no text)"
    print(f"--- Slide {i}: {head}")
    for t in texts[1:]:
        print(f"      • {t[:90]}")
    for x in issues:
        print(f"      !! {x}")
