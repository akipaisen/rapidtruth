# -*- coding: utf-8 -*-
"""Weave in-text Harvard citations into the Chapter 2 literature review,
so the review cites 20+ distinct sources (FAIX guide requirement)."""
import docx

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
doc = docx.Document(PATH)

# (paragraph start prefix, sentence to append) — appended text begins with a space
ADDITIONS = [
    ("The proliferation of digital misinformation has emerged",
     " The World Health Organization has described the surge of misleading health content "
     "during the COVID-19 pandemic as an “infodemic” that undermines public health "
     "responses (World Health Organization, 2020), and the Ministry of Health Malaysia has "
     "issued guidance to counter such health-related myths (Ministry of Health Malaysia, 2022). "
     "More broadly, the detection of false information on social media has become an active "
     "research area (Shu et al., 2017; Zhou and Zafarani, 2020)."),

    ("WhatsApp serves as the primary vector",
     " Prior studies have shown that text-based misinformation can be detected using linguistic "
     "and machine-learning features (Ahmed, Traore and Saad, 2017), and benchmark datasets such "
     "as LIAR have accelerated progress in automated fact verification (Wang, 2017)."),

    ("A specific challenge in the Malaysian context",
     " Multilingual transformer models have been shown to transfer effectively across languages "
     "(Pires, Schlinger and Garrette, 2019; Conneau et al., 2020), which is particularly relevant "
     "to this bilingual Malay-English setting."),

    ("Sebenarnya.my is a government-operated fact-checking portal",
     " (Malaysian Communications and Multimedia Commission, 2023)."),

    ("Bidirectional Encoder Representations from Transformers (BERT), introduced",
     " BERT builds on the transformer architecture introduced by Vaswani et al. (2017), and text "
     "classification using machine learning has a long research history (Sebastiani, 2002)."),

    ("BERT’s effectiveness in detecting health misinformation",
     " BERT-based approaches have been applied successfully to fake news detection, as "
     "demonstrated by FakeBERT (Kaliyar, Goswami and Narang, 2021), while hierarchical "
     "discourse-level models have also been explored for this task (Karimi and Tang, 2019)."),

    ("In the context of misinformation detection, FAISS enables virality tracking",
     " The semantic embeddings used for this comparison are generated using Sentence-BERT "
     "(Reimers and Gurevych, 2019)."),

    ("Although Fakeddit is a dominant benchmark",
     " The CoAID dataset (Cui and Lee, 2020) and other COVID-19 fake-news corpora (Patwa et al., "
     "2021) provide the health-specific, text-based training data better suited to this project."),

    ("Table 2.2 summarises the core technologies reviewed",
     " In addition, optical character recognition is performed using the Tesseract engine "
     "(Smith, 2007), and article text is extracted from URLs using trafilatura (Barbaresi, 2021)."),
]

applied = 0
for prefix, sentence in ADDITIONS:
    found = False
    for p in doc.paragraphs:
        if p.text.strip().startswith(prefix):
            p.add_run(sentence)
            applied += 1
            found = True
            break
    if not found:
        print("  ! NOT FOUND:", prefix[:50])

doc.save(PATH)
print("Applied", applied, "citation additions")

# Count distinct cited sources in the document body
import re
cites = set()
pat = re.compile(r"\(([A-Z][^()]*?\b(?:19|20)\d\d[a-z]?)\)")
for p in doc.paragraphs:
    for m in pat.findall(p.text):
        for part in m.split(";"):
            part = part.strip()
            if part:
                cites.add(part)
print("Approx distinct in-text citations found:", len(cites))
for c in sorted(cites):
    print("   ", c)
