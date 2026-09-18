# -*- coding: utf-8 -*-
"""Item 7: insert deployment diagram (Figure 5.1), renumber UX figures 5.1->5.2..5.6,
update UX in-text refs, and add M1/M2 confusion counts."""
import docx
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
DIA=r"C:\Users\Admin\Documents\RapidTruth\diagrams\deployment.png"
d=docx.Document(PATH)

def set_text(p,t):
    for r in list(p.runs): r._element.getparent().remove(r._element)
    p.add_run(t)
def find(pred): return next((p for p in d.paragraphs if pred(p.text.strip())), None)
log=[]

# 1) renumber UX figure CAPTIONS 5.x -> 5.(x+1)  (do high->low by matching description)
capmap=[("Mean participant ratings by construct.","Figure 5.6"),
        ("willingness to share","Figure 5.5"),
        ("Verdict returned by the bot","Figure 5.4"),
        ("own judgement of the messages","Figure 5.3"),
        ("Participant demographics","Figure 5.2")]
for desc,newnum in capmap:
    for p in d.paragraphs:
        if p.style.name=="Caption" and desc in p.text and p.text.strip().startswith("Figure"):
            rest=p.text.split(":",1)[1] if ":" in p.text else " "+desc
            set_text(p,newnum+":"+rest); log.append(newnum+" <- "+desc[:25]); break

# 2) update UX in-text refs (match by paragraph content)
refedits=[("The participant profile","Figure 5.1","Figure 5.2"),
          ("Half of the participants were aged","Figure 5.1","Figure 5.2"),
          ("Aggregating all 60 message-checks","Figure 5.2","Figure 5.3"),
          ("After forwarding each message to the bot","Figure 5.3","Figure 5.4"),
          ("Participants were also asked whether","Figure 5.4","Figure 5.5"),
          ("Participants also rated the system","Figure 5.5","Figure 5.6")]
for phrase,old,new in refedits:
    p=find(lambda s,ph=phrase:s.startswith(ph))
    if p and old in p.text: set_text(p,p.text.replace(old,new)); log.append(f"ref {old}->{new}")

# 3) insert deployment figure (Figure 5.1) in Public Deployment section
anchor=find(lambda s:"any member of the public can now message the bot" in s) or \
       find(lambda s:s.startswith("A Meta business portfolio"))
if anchor:
    # caption first (above? figures caption below) -> image then caption below
    img_p=OxmlElement("w:p"); anchor._p.addnext(img_p)
    ip=Paragraph(img_p,anchor._parent); ip.alignment=1
    ip.add_run().add_picture(DIA,width=Inches(6.0))
    cap_p=OxmlElement("w:p"); img_p.addnext(cap_p)
    cp=Paragraph(cap_p,anchor._parent)
    try: cp.style="Caption"
    except Exception: pass
    cp.add_run("Figure 5.1: RapidTruth deployment architecture using the WhatsApp Business Cloud API.")
    log.append("inserted deployment Figure 5.1")

# 4) add M1/M2 confusion counts to the confusion discussion
p=find(lambda s:s.startswith("The model correctly identified 77 of 84 fake claims"))
if p:
    set_text(p, p.text.strip()+" For comparison, the global model M1 caught only 46 of 84 fakes "
     "(TP = 46, FN = 38, FP = 27, TN = 30) and the local-only model M2 caught 72 (TP = 72, FN = 12, "
     "FP = 32, TN = 25); both made substantially more errors than the combined model M3, confirming "
     "that M3 performs best on the confusion-matrix counts as well.")
    log.append("added M1/M2 confusion counts")

d.save(PATH)
print("\n".join("- "+x for x in log))
