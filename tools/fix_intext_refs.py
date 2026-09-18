# -*- coding: utf-8 -*-
"""Item 4: update in-text table/section references to match final SEQ numbers."""
import docx
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)

def set_text(p,t):
    for r in list(p.runs): r._element.getparent().remove(r._element)
    p.add_run(t)

# (distinctive phrase, old, new)
edits=[
 ("Each functional requirement was verified", "Table 5.2", "Table 5.1"),
 ("reports the performance of the three models", "Table 5.3", "Table 5.2"),
 ("Treating FAKE as the positive class", "Table 5.4", "Table 5.3"),
 ("Participants also rated the system on a five-point", "Table 5.5", "Table 5.4"),
]
log=[]
for phrase, old, new in edits:
    for p in d.paragraphs:
        if p.style.name=="Caption": continue
        if phrase in p.text and old in p.text:
            set_text(p, p.text.replace(old,new)); log.append(f"{old}->{new}"); break

# Section 5.6 -> 5.5 (three-model section renumbered after moves)
n=0
for p in d.paragraphs:
    if p.style.name=="Caption": continue
    if "Section 5.6" in p.text:
        set_text(p, p.text.replace("Section 5.6","Section 5.5")); n+=1
log.append(f"Section 5.6->5.5 x{n}")

d.save(PATH)
print("\n".join("- "+x for x in log))
