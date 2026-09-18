# -*- coding: utf-8 -*-
import docx
path = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
d = docx.Document(path)
print("Inline images:", len(d.inline_shapes))
print("\n=== All captions / figure refs ===")
for p in d.paragraphs:
    t = p.text.strip()
    if t.startswith("Figure ") or t.startswith("Table ") or "Insert screenshot" in t:
        print(f"  <{p.style.name}> {t}")
print("\n=== Fakeddit check ===")
for i, p in enumerate(d.paragraphs):
    if "Fakeddit" in p.text:
        print(f"  <{p.style.name}> {p.text[:80]}")
