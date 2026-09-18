# -*- coding: utf-8 -*-
"""Item 6: update Hardware (dev PC) + Software (exact versions, + scikit-learn) tables."""
import docx
from docx.shared import Pt
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)

def cellset(cell,text,size=10,bold=False):
    cell.text=text
    for p in cell.paragraphs:
        for r in p.runs: r.font.size=Pt(size); r.font.bold=bold

sw=None; hw=None
for t in d.tables:
    hdr=[c.text.strip() for c in t.rows[0].cells]
    if hdr[:2]==["Software / Library","Version"]: sw=t
    if hdr[:1]==["Component"] and "Specification" in hdr: hw=t

# ---- Software: fix versions + Evolution->Cloud API ----
swver={
 "FastAPI + Uvicorn":"0.115.0 / 0.30.6",
 "FAISS":"1.8.0 (faiss-cpu)",
 "PostgreSQL":"16",
 "Redis":"7",
 "Docker":"Engine 27 / Compose v2",
 "PyMuPDF / trafilatura":"1.27 / 2.1.0",
}
for r in sw.rows[1:]:
    name=r.cells[0].text.strip()
    if name in swver: cellset(r.cells[1], swver[name])
    if name=="Evolution API":
        cellset(r.cells[0],"WhatsApp Business Cloud API")
        cellset(r.cells[1],"Graph API v21.0")
        cellset(r.cells[2],"WhatsApp gateway (production deployment)")
# add scikit-learn row
row=sw.add_row()
cellset(row.cells[0],"scikit-learn"); cellset(row.cells[1],"1.5.2")
cellset(row.cells[2],"Evaluation metrics (F1, confusion matrix) and stratified train/test split")
# add numpy row
row=sw.add_row()
cellset(row.cells[0],"NumPy"); cellset(row.cells[1],"1.26.4")
cellset(row.cells[2],"Numerical array operations")

# ---- Hardware: development machine (training PC) ----
hwmap={
 "Processor":"AMD Ryzen 7 7800X3D (8 cores / 16 threads)",
 "Memory (RAM)":"32 GB DDR5",
 "Storage":"512 GB NVMe SSD + 960 GB SATA SSD",
 "Graphics":"NVIDIA GeForce RTX 5070 (used for model fine-tuning)",
}
for r in hw.rows[1:]:
    name=r.cells[0].text.strip()
    if name in hwmap: cellset(r.cells[1], hwmap[name])
# add motherboard row
row=hw.add_row(); cellset(row.cells[0],"Motherboard"); cellset(row.cells[1],"MSI B850M Gaming Plus WIFI")

d.save(PATH)
print("requirements tables updated")
