# -*- coding: utf-8 -*-
"""Insert flowchart/architecture figures and the Fakeddit benchmark subsection
into the filled PSM report."""
import docx
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
DIAG = r"C:\Users\Admin\Documents\RapidTruth\diagrams"

doc = docx.Document(PATH)

HEADINGS = {"Heading 1", "Heading 2", "Heading 3"}


def is_heading_el(el):
    if el.tag != qn('w:p'):
        return False
    pPr = el.find(qn('w:pPr'))
    if pPr is None:
        return False
    ps = pPr.find(qn('w:pStyle'))
    if ps is None:
        return False
    return ps.get(qn('w:val')) in ('Heading1', 'Heading2', 'Heading3')


def find_heading(prefix, level=None):
    for p in doc.paragraphs:
        if level and p.style.name != level:
            continue
        if p.style.name in HEADINGS and p.text.strip().startswith(prefix):
            return p
    return None


def find_para(prefix):
    for p in doc.paragraphs:
        if p.text.strip().startswith(prefix):
            return p
    return None


def section_last_elem(h_para):
    """Return the last content element of a subsection (before next heading)."""
    last = h_para._p
    sib = last.getnext()
    while sib is not None and not is_heading_el(sib):
        last = sib
        sib = sib.getnext()
    return last


def make_image_para(img_path, width_in):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    r.add_picture(img_path, width=Inches(width_in))
    return p


def make_caption(text):
    p = doc.add_paragraph(style='Caption')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(text)
    return p


def make_placeholder(sysname):
    p = doc.add_paragraph(style='Body Text 2')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("[ Insert screenshot of " + sysname + " here ]")
    r.italic = True
    r.font.color.rgb = docx.shared.RGBColor(0x80, 0x80, 0x80)
    return p


def insert_existing_system(h3_prefix, img, width, fc_caption, ss_caption, sysname):
    """Insert flowchart + caption, then a screenshot placeholder + caption."""
    h = find_heading(h3_prefix, 'Heading 3')
    if h is None:
        print("  ! subsection not found:", h3_prefix); return
    anchor = section_last_elem(h)
    img_p = make_image_para(img, width)
    fc_cap = make_caption(fc_caption)
    ph = make_placeholder(sysname)
    ss_cap = make_caption(ss_caption)
    # chain after anchor in order: image -> fc caption -> placeholder -> ss caption
    anchor.addnext(img_p._p)
    img_p._p.addnext(fc_cap._p)
    fc_cap._p.addnext(ph._p)
    ph._p.addnext(ss_cap._p)
    print("  inserted flowchart + screenshot placeholder for:", h3_prefix)


def insert_image_before_caption(caption_prefix, img, width):
    cap = find_para(caption_prefix)
    if cap is None:
        print("  ! caption not found:", caption_prefix); return
    img_p = make_image_para(img, width)
    cap._p.addprevious(img_p._p)
    print("  inserted image before caption:", caption_prefix)


# ─── 1. Existing-system flowcharts + screenshot placeholders (Chapter 2) ──
print("Chapter 2 existing-system flowcharts + screenshot placeholders:")
insert_existing_system("Sebenarnya.my", DIAG + r"\fig_sebenarnya_flow.png", 3.0,
    "Figure 2.1: Workflow of Sebenarnya.my",
    "Figure 2.2: Screenshot of the Sebenarnya.my portal", "Sebenarnya.my")
insert_existing_system("AIFA", DIAG + r"\fig_aifa_flow.png", 3.0,
    "Figure 2.3: Workflow of the AIFA Chatbot",
    "Figure 2.4: Screenshot of the AIFA WhatsApp chatbot", "the AIFA chatbot")
insert_existing_system("BeritaDebunked", DIAG + r"\fig_beritadebunked_flow.png", 3.0,
    "Figure 2.5: Workflow of BeritaDebunked",
    "Figure 2.6: Screenshot of the BeritaDebunked extension", "BeritaDebunked")
insert_existing_system("MyCheck", DIAG + r"\fig_mycheck_flow.png", 3.0,
    "Figure 2.7: Workflow of MyCheck Malaysia",
    "Figure 2.8: Screenshot of a MyCheck Malaysia fact-check", "MyCheck Malaysia")

# ─── 2. Chapter 4 figures (architecture + process flow) ──────────
print("Chapter 4 figures:")
insert_image_before_caption("Figure 4.1:", DIAG + r"\fig_rapidtruth_arch.png", 6.0)
insert_image_before_caption("Figure 4.2:", DIAG + r"\fig_rapidtruth_flow.png", 4.6)

# ─── 3. Fakeddit benchmark subsection (Chapter 2) ────────────────
print("Fakeddit subsection:")
summary_h = find_heading("Summary of Literature Review", 'Heading 2')
FAKEDDIT_P1 = (
    "Fakeddit, introduced by Nakamura, Levy and Wang (2020), is a large-scale multimodal "
    "benchmark dataset for fake news detection. It contains over one million samples "
    "collected from Reddit, each comprising text, an associated image, and metadata, and is "
    "labelled at three levels of granularity: 2-way (real versus fake), 3-way, and 6-way "
    "(fine-grained categories such as satire, manipulated content, and misleading content). "
    "Because it pairs text with images at scale, Fakeddit has become a widely used benchmark "
    "for evaluating multimodal fake-news detection models.")
FAKEDDIT_P2 = (
    "Although Fakeddit is a dominant benchmark in the multimodal fake-news literature, it is "
    "not directly suitable as the primary training source for RapidTruth for two reasons. "
    "First, its content is general-domain English drawn from Reddit, whereas RapidTruth targets "
    "health-specific misinformation in the bilingual English-Malay Malaysian context. Second, "
    "RapidTruth treats images and documents as carriers of text rather than as independent "
    "visual evidence; once Optical Character Recognition extracts the embedded text, "
    "classification is performed on that text. For these reasons, RapidTruth is trained on the "
    "health-focused CoAID dataset augmented with a curated set of Malay health claims, while "
    "Fakeddit is retained as a reference benchmark that situates this work within the broader "
    "multimodal misinformation-detection field and motivates future extension to genuine "
    "image-based verification.")
if summary_h is not None:
    h3 = doc.add_paragraph(style='Heading 3'); h3.add_run("Fakeddit Multimodal Benchmark Dataset")
    p1 = doc.add_paragraph(style='Body Text 2'); p1.add_run(FAKEDDIT_P1)
    p2 = doc.add_paragraph(style='Body Text 2'); p2.add_run(FAKEDDIT_P2)
    summary_h._p.addprevious(h3._p)
    summary_h._p.addprevious(p1._p)
    summary_h._p.addprevious(p2._p)
    print("  inserted Fakeddit subsection before Summary of Literature Review")

# ─── 4. Fakeddit reference ───────────────────────────────────────
ref = find_para("Theusen")
if ref is not None:
    rp = doc.add_paragraph(style='Body Text 3')
    rp.add_run("Nakamura, K., Levy, S., and Wang, W. Y. (2020). Fakeddit: A New Multimodal "
               "Benchmark Dataset for Fine-grained Fake News Detection. Proceedings of the 12th "
               "Language Resources and Evaluation Conference (LREC), 6149-6157.")
    ref._p.addprevious(rp._p)
    print("  inserted Fakeddit reference")

doc.save(PATH)
# count embedded images
imgs = len(doc.inline_shapes)
print("\nSaved. Inline images now:", imgs, "| paragraphs:", len(doc.paragraphs))
