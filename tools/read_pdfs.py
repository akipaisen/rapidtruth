# -*- coding: utf-8 -*-
import fitz  # PyMuPDF

pdfs = {
    "writing_guide.txt": r"C:\Users\Admin\Downloads\FYP-Writing-Guide-2024_v3 (ICA)_2024 (2).pdf",
    "impl_guidelines.txt": r"C:\Users\Admin\Downloads\FYP-Implementation-Guidelines-2025_FAIX.pdf",
}
for out, path in pdfs.items():
    d = fitz.open(path)
    parts = []
    for i, page in enumerate(d):
        t = page.get_text()
        if t.strip():
            parts.append(f"\n----- PAGE {i+1} -----\n{t}")
    d.close()
    outpath = r"C:\Users\Admin\Documents\RapidTruth\tools\\" + out
    with open(outpath, "w", encoding="utf-8") as f:
        f.write("".join(parts))
    print("wrote", outpath, "chars:", sum(len(p) for p in parts))
