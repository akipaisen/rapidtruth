# -*- coding: utf-8 -*-
import docx
d = docx.Document(r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx")
show = False
for p in d.paragraphs:
    s = p.style.name; t = p.text.strip()
    if s == 'Heading 1' and t.upper() in ('RESULTS AND DISCUSSION', 'CONCLUSION'):
        show = True
    elif s == 'Heading 1' and t.upper() in ('REFERENCES',):
        show = False
    if show and t:
        if s.startswith('Heading'):
            print(f"\n<{s}> {t}")
        else:
            print(f"  [{s}] {t[:200]}")
