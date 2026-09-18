# -*- coding: utf-8 -*-
"""Items 7/8/10: Conclusion (strengths/weaknesses/contribution/high-level summary),
technical-depth extraction paragraph, and software references."""
import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)

def set_text(p,t):
    for r in list(p.runs): r._element.getparent().remove(r._element)
    p.add_run(t)
def find(pred):
    return next((p for p in d.paragraphs if pred(p.text.strip())), None)
def append_sentence(pred, extra):
    p=find(pred)
    if p: set_text(p, p.text.strip()+extra)
    return p
log=[]

# --- Item 8: strengths (append UX value) ---
if append_sentence(lambda s:s.startswith("RapidTruth demonstrates several clear strengths"),
 " In the user-experience study, participants who were frequently unsure about a message before "
 "using the bot were able to reach a clear decision afterwards, indicating that the tool provides "
 "practical value to ordinary users."):
    log.append("strengths += UX value")

# --- weaknesses (append user-study limitation) ---
if append_sentence(lambda s:s.startswith("The project also has weaknesses"),
 " The user-experience study was also small (ten participants) and, because participants chose their "
 "own messages, it lacked a controlled ground-truth set; it therefore measures perceived usefulness "
 "rather than classification accuracy."):
    log.append("weaknesses += user-study limitation")

# --- contribution tied to objectives ---
if append_sentence(lambda s:s.startswith("RapidTruth contributes a practical, accessible tool"),
 " In relation to its objectives, the project achieved all three: (i) a bilingual (Malay and English) "
 "WhatsApp fact-checker was designed and implemented; (ii) a controlled three-model experiment "
 "demonstrated that supplementing global data with locally-sourced Malaysian data raises overall "
 "accuracy from 53.9% to 92.9% (macro-F1 0.53 to 0.93) and Malay-language accuracy from 17.7% to "
 "95.2%; and (iii) the system was deployed on the official WhatsApp Business Cloud API and evaluated "
 "through offline testing and a user-experience study."):
    log.append("contribution += objective mapping")

# --- high-level Summary (replace detailed one) ---
p=find(lambda s:s.startswith("This project set out to design, implement, and evaluate a bilingual"))
if p:
    set_text(p, "This chapter concluded the project by identifying its strengths and weaknesses, "
     "proposing improvements, and stating its contribution. Overall, RapidTruth achieved the three "
     "objectives set out in Chapter 1: a bilingual WhatsApp health-misinformation fact-checker was "
     "designed and built, locally-sourced Malaysian data was shown to substantially improve "
     "detection, and the system was deployed and evaluated. The project therefore provides a solid, "
     "evidence-based foundation for future work on local-language health-misinformation detection.")
    log.append("Summary -> high-level")

# --- Item 7: technical-depth extraction paragraph (after AI Component Design) ---
anchor=find(lambda s:s.startswith("The classification is complemented by two further AI components"))
if anchor:
    new_p=OxmlElement("w:p"); anchor._p.addnext(new_p)
    np=Paragraph(new_p, anchor._parent)
    try: np.style=anchor.style
    except Exception: pass
    np.add_run("Before classification, non-text inputs are converted to text by dedicated extractors. "
     "Images are processed with the Tesseract OCR engine configured for Malay and English (msa+eng), "
     "which segments the image and recognises the characters in a screenshot or poster. PDF documents "
     "are parsed with PyMuPDF, which reads the embedded text layer page by page. Article links are "
     "handled with trafilatura, which downloads the page and extracts the main article body while "
     "discarding navigation and boilerplate. In every case the extracted text is length-capped and "
     "cleaned \u2014 removing social-media chrome such as handles, timestamps and view counts \u2014 "
     "before it is passed to the same BERT classifier, so all four input types flow through one common "
     "pipeline.")
    log.append("added extraction technical-depth paragraph")

# --- Item 10: software references (Harvard, alphabetical) ---
NEW=[
 "Docker Inc., 2024. Docker Documentation. [online] Available at: https://docs.docker.com "
 "[Accessed 15 September 2026].",
 "Paszke, A. et al., 2019. PyTorch: An Imperative Style, High-Performance Deep Learning Library. "
 "In: Advances in Neural Information Processing Systems (NeurIPS).",
 "Pedregosa, F. et al., 2011. Scikit-learn: Machine Learning in Python. Journal of Machine Learning "
 "Research, 12, pp.2825\u20132830.",
 "Python Software Foundation, 2024. Python Language Reference, version 3.10. [online] Available at: "
 "https://www.python.org [Accessed 15 September 2026].",
]
P=d.paragraphs
ref_i=appx_i=None
for i,p in enumerate(P):
    if p.style.name.startswith("Heading 1") and p.text.strip().lower()=="references": ref_i=i
    if p.style.name.startswith("Heading 1") and p.text.strip().upper().startswith("APPEND"): appx_i=i; break
refs=[P[i] for i in range(ref_i+1,appx_i) if P[i].text.strip()]
rstyle=refs[0].style.name if refs else "Normal"
def key(t): return t.strip().lower()
for nr in NEW:
    target=next((rp for rp in refs if key(rp.text)>key(nr)), None)
    new_p=OxmlElement("w:p")
    (target._p if target else P[appx_i]._p).addprevious(new_p)
    np=Paragraph(new_p, P[appx_i]._parent)
    try: np.style=rstyle
    except Exception: pass
    np.add_run(nr); refs.append(np); refs.sort(key=lambda x:key(x.text))
log.append(f"added {len(NEW)} software references")

d.save(PATH)
print("\n".join("- "+x for x in log))
