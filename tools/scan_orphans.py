# -*- coding: utf-8 -*-
import docx
PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
d = docx.Document(PATH)

orphans = ["DIG Watch", "OpenGov Asia", "Schuldt", "Sommerville", "Mat Isa",
           "Zulkarnain", "Evolution API, 2024", "FastAPI Documentation", "Sfikas"]

# Build the set of reference-list surnames (Body Text 3 paragraphs)
refs = [p.text.strip() for p in d.paragraphs if p.style.name == 'Body Text 3' and p.text.strip()]
print("=== REFERENCE LIST (", len(refs), "entries) — first word of each ===")
print(", ".join(sorted(set(r.split(",")[0] for r in refs))))

print("\n=== CONTEXT OF ORPHAN CITATIONS ===")
for o in orphans:
    for p in d.paragraphs:
        if o in p.text:
            # find the sentence containing it
            idx = p.text.find(o)
            seg = p.text[max(0, idx-60):idx+40]
            print(f"\n[{o}]  ...{seg}...")
            break
