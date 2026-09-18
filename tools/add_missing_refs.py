# -*- coding: utf-8 -*-
import docx
PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
doc = docx.Document(PATH)

def new_ref(text):
    p = doc.add_paragraph(style='Body Text 3')
    p.add_run(text)
    return p._p

def find_ref(prefix):
    for p in doc.paragraphs:
        if p.style.name == 'Body Text 3' and p.text.strip().startswith(prefix):
            return p._p
    return None

# Insert alphabetically: Evolution + FastAPI before Johnson; Sommerville before Vaswani
johnson = find_ref("Johnson")
vaswani = find_ref("Vaswani")

if johnson is not None:
    johnson.addprevious(new_ref(
        "Evolution API, 2024. Evolution API documentation: open-source WhatsApp gateway. "
        "[online] Available at: <https://doc.evolution-api.com> [Accessed 2025]."))
    johnson.addprevious(new_ref(
        "FastAPI Documentation, 2024. FastAPI: modern, fast (high-performance) web framework "
        "for building APIs with Python. [online] Available at: <https://fastapi.tiangolo.com> "
        "[Accessed 2025]."))
if vaswani is not None:
    vaswani.addprevious(new_ref(
        "Sommerville, I., 2016. Software Engineering. 10th ed. Harlow: Pearson Education Limited."))

doc.save(PATH)
refs = [p.text for p in doc.paragraphs if p.style.name == 'Body Text 3' and p.text.strip()]
print("Reference list now has", len(refs), "entries")
