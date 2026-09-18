# -*- coding: utf-8 -*-
"""Reframe deployment in the report: present WhatsApp Business Cloud API as the
actual (two-stage) deployment plan, mention the LID hiccup, and remove it from
the 'Propositions for Improvement' (future-work) framing."""
import docx
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
doc = docx.Document(PATH)


def set_text(p, text):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    p.add_run(text)


def find_para(prefix):
    for p in doc.paragraphs:
        if p.text.strip().startswith(prefix):
            return p
    return None


def find_heading(text, level):
    for p in doc.paragraphs:
        if p.style.name == level and p.text.strip() == text:
            return p
    return None


# ── 1. Edit Ch6 weaknesses paragraph (reframe gateway/LID, point to Ch5 deployment) ──
w = find_para("The project also has weaknesses.")
set_text(w,
    "The project also has weaknesses. During live deployment testing, the unofficial Evolution "
    "gateway could not deliver replies to senders whose phone numbers are masked by WhatsApp's "
    "Linked Identifier (LID) privacy addressing; this constraint of the gateway is addressed by "
    "the WhatsApp Business Cloud API deployment described in Chapter 5. In addition, the training "
    "data remains weighted towards COVID-19 content, which can reduce confidence on other health "
    "topics, and evidence retrieval relies on keyword-based full-text search rather than semantic "
    "vector search, so heavily paraphrased claims may occasionally miss a relevant fact.")

# ── 2. Edit Ch6 Propositions for Improvement (remove deployment; keep genuine improvements) ──
prop = find_para("Several improvements are proposed.")
set_text(prop,
    "Several improvements are proposed. First, the RAG module can be upgraded to semantic "
    "retrieval using pgvector embeddings, allowing it to match paraphrased claims more robustly "
    "than keyword search. Second, the training dataset can be expanded with a larger and more "
    "balanced collection of Malay health claims across many topics to improve generalisation "
    "beyond COVID-19. Third, an administrative dashboard could be added for monitoring usage and "
    "updating the verified-facts database. Finally, support for additional Malaysian languages "
    "such as Mandarin and Tamil would broaden the system's reach.")

# ── 3. Insert a Deployment section in Ch5, before the Ch5 "Summary" heading ──
# locate Ch5 Summary (the H2 'Summary' inside RESULTS AND DISCUSSION)
anchor = None
in_ch5 = False
for p in doc.paragraphs:
    if p.style.name == 'Heading 1' and p.text.strip().upper() == 'RESULTS AND DISCUSSION':
        in_ch5 = True
    elif p.style.name == 'Heading 1' and p.text.strip().upper() == 'CONCLUSION':
        in_ch5 = False
    if in_ch5 and p.style.name == 'Heading 2' and p.text.strip() == 'Summary':
        anchor = p
        break

DEPLOY = [
    ('Heading 2', "Deployment"),
    ('Body Text 2',
     "RapidTruth is deployed as a live WhatsApp service through a messaging gateway connected to "
     "a dedicated project number. During PSM 1, the system was deployed and tested on the "
     "open-source Evolution API gateway, which links to WhatsApp through the multi-device "
     "(linked-device) protocol. This confirmed that the complete pipeline operates correctly on "
     "live WhatsApp traffic, receiving real messages and returning verification results."),
    ('Body Text 2',
     "During live deployment testing, a limitation of the unofficial gateway was identified. "
     "WhatsApp has introduced a privacy addressing scheme known as the Linked Identifier (LID), "
     "which masks the real phone numbers of incoming senders. The Evolution gateway is unable to "
     "deliver replies to these masked LID addresses, which prevented the bot from responding to "
     "some external users, even though the BERT classification, RAG evidence retrieval, and FAISS "
     "virality components all functioned correctly. This is a constraint of the unofficial "
     "gateway, not of the RapidTruth pipeline itself."),
    ('Body Text 2',
     "To deploy RapidTruth as a fully public service, the system will migrate to the official "
     "WhatsApp Business Cloud API provided by Meta. Unlike the unofficial gateway, the Cloud API "
     "delivers each sender's verified phone number, removing the LID limitation entirely, and "
     "provides an officially supported and scalable channel suitable for public use. The "
     "deployment therefore proceeds in two stages: a working gateway-based deployment validated "
     "in PSM 1, followed by the official WhatsApp Business Cloud API deployment in PSM 2. The "
     "messaging layer is switched from the Evolution gateway to the Cloud API while the BERT, "
     "RAG, and FAISS components remain unchanged, so the core fact-checking capability carries "
     "over directly to the production deployment."),
]
for style, text in DEPLOY:
    np = doc.add_paragraph(style=style)
    np.add_run(text)
    anchor._p.addprevious(np._p)

# ── 4. Tweak Ch5 Summary to mention deployment ──
set_text(anchor.paragraphs[0] if hasattr(anchor, 'paragraphs') else anchor, "Summary")  # keep heading text
# update the summary body (paragraph right after the anchor heading)
summ_body = None
nxt = anchor._p.getnext()
if nxt is not None and nxt.tag == qn('w:p'):
    from docx.text.paragraph import Paragraph
    summ_body = Paragraph(nxt, anchor._parent)
if summ_body is not None and summ_body.text.strip().startswith("This chapter reported"):
    set_text(summ_body,
        "This chapter reported the evaluation of the AI techniques (approximately 95% accuracy), "
        "the successful functional testing of RapidTruth across all input types, and the "
        "two-stage deployment approach culminating in the WhatsApp Business Cloud API. The "
        "conclusions are drawn in Chapter 6.")

doc.save(PATH)
print("Deployment reframing applied: Ch5 Deployment section added; Ch6 weaknesses + propositions updated.")
