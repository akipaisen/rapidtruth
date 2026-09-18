# -*- coding: utf-8 -*-
"""
Restructure RapidTruth_PSM_Report.docx to the FAIX Type II (Product) guide:
- Ch1: add 1.7 Report Organisation, 1.8 Summary
- Ch2: add Technique table, 2.4 Project Requirements (SW/HW/Other), 2.5 Schedule + Gantt
- Ch3: rebuild -> Problem Analysis + Requirement Analysis (Data/Functional/Non-func/Others)
- Ch4: rebuild -> High-Level Design (Architecture/IO/Database) + AI Component Design + Software Design
- Ch5: rebuild -> Evaluation of AI Techniques + Testing of Functional Requirement
- Ch6: rebuild -> Weaknesses & Strengths / Propositions / Contribution / Summary
- References: replace placeholders with 20+ real Harvard references
"""
import docx
from docx.shared import Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM_Report.docx"
DIAG = r"C:\Users\Admin\Documents\RapidTruth\diagrams"
doc = docx.Document(PATH)
body = doc.element.body


# ───────────────────────── helpers ─────────────────────────
def style_val(el):
    pPr = el.find(qn('w:pPr'))
    if pPr is None: return ""
    ps = pPr.find(qn('w:pStyle'))
    return ps.get(qn('w:val')) if ps is not None else ""

def is_h1(el): return el.tag == qn('w:p') and style_val(el) == 'Heading1'
def is_heading(el): return el.tag == qn('w:p') and style_val(el) in ('Heading1','Heading2','Heading3')
def has_sect(el):
    if el.tag != qn('w:p'): return False
    pPr = el.find(qn('w:pPr'))
    return pPr is not None and pPr.find(qn('w:sectPr')) is not None

def el_text(el): return "".join(t.text or "" for t in el.iter(qn('w:t')))

def find_h1(text):
    for p in doc.paragraphs:
        if p.style.name == 'Heading 1' and p.text.strip().upper() == text.upper():
            return p._p
    raise RuntimeError("H1 not found: " + text)

def clear_runs(el):
    for c in list(el):
        if c.tag in (qn('w:r'), qn('w:hyperlink'), qn('w:bookmarkStart'), qn('w:bookmarkEnd')):
            el.remove(c)

# builders (append at end; caller relocates the element)
def P(style, runs):
    p = doc.add_paragraph(style=style)
    for text, bold in runs:
        r = p.add_run(text)
        if bold: r.bold = True
    return p._p

def CAP(text):
    p = doc.add_paragraph(style='Caption'); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(text); return p._p

def IMG(path, width):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Inches(width)); return p._p

def TBL(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = 'Table Grid'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""
        rr = c.paragraphs[0].add_run(h); rr.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row): cells[i].text = str(v)
    return t._tbl

def build(item):
    k = item[0]
    if k == 'h2':  return P('Heading 2', [(item[1], False)])
    if k == 'h3':  return P('Heading 3', [(item[1], False)])
    if k == 'h4':  return P('Heading 4', [(item[1], False)])
    if k == 'p':   return P('Body Text 2', [(item[1], False)])
    if k == 'pb':  return P('Body Text 2', [(item[1], True), (item[2], False)])
    if k == 'cap': return CAP(item[1])
    if k == 'img': return IMG(item[1], item[2])
    if k == 'tbl': return TBL(item[1], item[2])
    raise RuntimeError("bad item " + k)

def insert_before(anchor_el, items):
    for it in items:
        anchor_el.addprevious(build(it))

def rebuild_chapter(h1_text, items):
    he = find_h1(h1_text)
    region, sib = [], he.getnext()
    while sib is not None and not is_h1(sib):
        region.append(sib); sib = sib.getnext()
    anchor = None
    for el in region:
        if has_sect(el): anchor = el
    for el in region:
        if el is not anchor: el.getparent().remove(el)
    clear_runs(anchor)
    for it in items:
        anchor.addprevious(build(it))


# ═══════════════ CHAPTER 1: add 1.7, 1.8 ═══════════════
# anchor = section-break paragraph between Ch1 and Ch2
he = find_h1("INTRODUCTION")
ch1_anchor, sib = None, he.getnext()
while sib is not None and not is_h1(sib):
    if has_sect(sib): ch1_anchor = sib
    sib = sib.getnext()

CH1_ADD = [
    ('h2', 'Report Organisation'),
    ('p', "This report is organised into six chapters. Chapter 1 introduces the project "
          "background, problem statement, objectives, scope, significance, and expected output. "
          "Chapter 2 reviews the literature on health misinformation and the existing fact-checking "
          "platforms, examines the core technologies adopted, and presents the project methodology, "
          "requirements, and schedule. Chapter 3 presents the requirement analysis, including the "
          "analysis of the current process and the data, functional, and non-functional "
          "requirements. Chapter 4 describes the system design, covering the high-level "
          "architecture, input and output design, database design, and the design of the AI "
          "components. Chapter 5 presents the results and discussion, including the evaluation of "
          "the AI techniques and the testing of the functional requirements. Chapter 6 concludes "
          "the report with the strengths and weaknesses of the project, proposals for improvement, "
          "and the project contribution."),
    ('h2', 'Summary'),
    ('p', "This chapter has introduced the RapidTruth project, outlining the problem of health "
          "misinformation in Malaysia, the objectives and scope of the project, its significance, "
          "and its expected output. The next chapter reviews the relevant literature and existing "
          "systems, and presents the methodology adopted for the project."),
]
insert_before(ch1_anchor, CH1_ADD)
print("Ch1: added Report Organisation + Summary")


# ═══════════════ CHAPTER 2: technique table + 2.4 + 2.5 ═══════════════
# (a) Technique comparison table -> before "Summary of Literature Review"
def find_h2(text):
    for p in doc.paragraphs:
        if p.style.name == 'Heading 2' and p.text.strip() == text:
            return p._p
    return None

lit_summary = find_h2("Summary of Literature Review")
TECH_TABLE = [
    ('p', "Table 2.2 summarises the core technologies reviewed for this project, together with "
          "their role in RapidTruth and the main reason for their selection over alternatives."),
    ('cap', 'Table 2.2: Comparison of Core Technologies Reviewed'),
    ('tbl', ["Technology", "Role in RapidTruth", "Why chosen over alternatives"], [
        ["Multilingual BERT", "Health claim classification", "Encoder model ideal for classification; native Malay+English support; runs on CPU (unlike large LLMs such as Llama/GPT)"],
        ["RAG + PostgreSQL", "Evidence retrieval", "Grounds verdicts in verified facts; avoids LLM hallucination; lightweight full-text search"],
        ["FAISS", "Virality tracking", "Fast semantic similarity search; detects reworded repeats"],
        ["FastAPI", "Backend orchestration", "Asynchronous, high-performance, production-ready Python framework"],
        ["Evolution API", "WhatsApp gateway", "Open-source; no Meta Business approval needed for prototype"],
    ]),
]
insert_before(lit_summary, TECH_TABLE)
print("Ch2: added technique comparison table")

# (b) 2.4 Project Requirements + 2.5 Schedule -> before the final Ch2 "Summary"
paras = doc.paragraphs
i_lit = next(i for i,p in enumerate(paras) if p.style.name=='Heading 1' and p.text.strip().upper().startswith("LITERATURE REVIEW"))
i_req = next(i for i,p in enumerate(paras) if p.style.name=='Heading 1' and p.text.strip().upper()=="REQUIREMENT ANALYSIS")
ch2_summary = None
for p in paras[i_lit:i_req]:
    if p.style.name == 'Heading 2' and p.text.strip() == 'Summary':
        ch2_summary = p._p
CH2_ADD = [
    ('h2', 'Project Requirements'),
    ('p', "This section lists the software, hardware, and other requirements needed to develop "
          "and deploy the RapidTruth system."),
    ('h3', 'Software Requirement'),
    ('p', "Table 2.3 lists the software, frameworks, and libraries used to build the system."),
    ('cap', 'Table 2.3: Software Requirements'),
    ('tbl', ["Software / Library", "Version", "Purpose"], [
        ["Windows", "11", "Development operating system"],
        ["Python", "3.10", "Primary programming language"],
        ["FastAPI + Uvicorn", "Latest", "Asynchronous backend and ASGI server"],
        ["Transformers (Hugging Face)", "4.44.2", "BERT loading and fine-tuning"],
        ["PyTorch", "2.4.1", "Deep-learning backend"],
        ["sentence-transformers", "3.1.1", "Embeddings for virality"],
        ["FAISS", "Latest", "Vector similarity search"],
        ["PostgreSQL", "Latest", "Verified-facts database (RAG)"],
        ["Redis", "Latest", "Supporting in-memory service"],
        ["Evolution API", "1.8.2", "WhatsApp gateway"],
        ["Docker", "Latest", "Containerised services"],
        ["Tesseract OCR", "5.5", "Image text extraction (eng+msa)"],
        ["PyMuPDF / trafilatura", "Latest", "PDF and web article extraction"],
    ]),
    ('h3', 'Hardware Requirement'),
    ('p', "Table 2.4 lists the hardware used. As the model is trained and served on the CPU, no "
          "dedicated GPU is required, which keeps the deployment cost low."),
    ('cap', 'Table 2.4: Hardware Requirements'),
    ('tbl', ["Component", "Specification"], [
        ["Processor", "Intel Core i5/i7 (or equivalent), multi-core"],
        ["Memory (RAM)", "16 GB"],
        ["Storage", "256 GB SSD"],
        ["Graphics", "Not required (CPU inference)"],
        ["Network", "Stable broadband connection"],
        ["Mobile Device", "Smartphone with WhatsApp"],
    ]),
    ('h3', 'Other Requirements'),
    ('p', "Other requirements include a stable internet connection for the WhatsApp gateway and "
          "model downloads, a WhatsApp account for testing, and access to authoritative health "
          "sources (WHO, KKM, CDC) for populating the verified-facts database."),
    ('h2', 'Project Schedule and Milestones'),
    ('p', "The project is carried out across two semesters (PSM I and PSM II) following the Agile "
          "methodology described in the previous section. PSM I covers planning, literature review, "
          "requirement analysis, and design, while PSM II covers the four implementation sprints, "
          "testing, and evaluation. Figure 2.10 presents the project schedule as a Gantt chart."),
    ('img', DIAG + r"\fig_gantt.png", 6.2),
    ('cap', 'Figure 2.10: RapidTruth Project Schedule (Gantt Chart)'),
]
insert_before(ch2_summary, CH2_ADD)
print("Ch2: added Project Requirements + Schedule (Gantt)")


# ═══════════════ CHAPTER 3: REQUIREMENT ANALYSIS (rebuild) ═══════════════
CH3 = [
    ('h2', 'Introduction'),
    ('p', "This chapter presents the requirement analysis for RapidTruth. It first analyses the "
          "current process by which Malaysian users attempt to verify health information, then "
          "specifies the data, functional, non-functional, and other requirements derived from "
          "that analysis and from the objectives defined in Chapter 1."),
    ('h2', 'Problem Analysis'),
    ('p', "At present, when a Malaysian user receives a suspicious health message on WhatsApp, "
          "there is no convenient way to verify it. As illustrated in Figure 3.1, the user is left "
          "unsure of the claim's accuracy and typically responds in one of three ways: ignoring it "
          "(and possibly believing it), forwarding it to others (spreading the misinformation "
          "further), or manually searching Google or the Sebenarnya.my portal. Manual searching is "
          "slow, requires leaving WhatsApp, and frequently returns inconsistent results or no "
          "health-specific answer in Malay. As a result, health misinformation continues to "
          "circulate unchecked."),
    ('img', DIAG + r"\fig_current_system.png", 3.6),
    ('cap', 'Figure 3.1: Current Manual Health-Verification Process'),
    ('p', "This analysis confirms the need for an automated, WhatsApp-native verification system "
          "that returns an instant, evidence-based verdict in both English and Malay, removing the "
          "friction of the current manual process."),
    ('h2', 'Requirement Analysis'),
    ('h3', 'Data Requirement'),
    ('p', "The system accepts four types of input from the user: plain text, images, PDF documents, "
          "and article URLs. All inputs are converted to text before processing. The system stores "
          "two categories of data: a collection of verified medical facts used for evidence "
          "retrieval, and a log of every processed message used for auditing and virality tracking. "
          "Table 3.1 presents the data dictionary for the main inputs and stored data."),
    ('cap', 'Table 3.1: Data Dictionary'),
    ('tbl', ["Data Item", "Type", "Description"], [
        ["input_text", "Text", "Health claim text (typed, or extracted from image/PDF/URL)"],
        ["media_type", "Text", "image / document / empty"],
        ["truth_score", "Numeric", "Probability of being real (0-100)"],
        ["verdict", "Text", "REAL / FAKE / UNCERTAIN"],
        ["evidence", "Text", "Verified fact retrieved from the database"],
        ["is_viral", "Boolean", "Whether a similar message was seen before"],
        ["verified_fact", "Text", "Authoritative medical fact (WHO/KKM/CDC)"],
    ]),
    ('h3', 'Functional Requirement'),
    ('p', "The functional requirements specify the services that the system must provide. They are "
          "summarised in the use case diagram in Figure 3.2 and described below."),
    ('img', DIAG + r"\fig_usecase.png", 5.3),
    ('cap', 'Figure 3.2: RapidTruth Use Case Diagram'),
    ('pb', "Multimodal message reception: ", "the system shall receive text, image, PDF, and URL messages via WhatsApp."),
    ('pb', "Text extraction: ", "the system shall extract text from images (OCR), PDFs (PyMuPDF), and URLs (trafilatura)."),
    ('pb', "Classification: ", "the system shall classify each claim with BERT and return a Truth Score and a verdict (REAL/FAKE/UNCERTAIN)."),
    ('pb', "Evidence retrieval: ", "the system shall retrieve a relevant verified medical fact as justification."),
    ('pb', "Virality detection: ", "the system shall flag messages similar to previously seen ones."),
    ('pb', "Automated reply: ", "the system shall send a formatted bilingual reply containing the verdict, score, evidence, and any alert."),
    ('h3', 'Non-functional Requirement'),
    ('pb', "Performance: ", "a text claim should be answered within a few seconds."),
    ('pb', "Accuracy: ", "the classifier should achieve at least 90% accuracy."),
    ('pb', "Availability: ", "the service should be able to run continuously (24/7)."),
    ('pb', "Usability: ", "the system should be usable entirely within WhatsApp, with no app install."),
    ('pb', "Bilingual support: ", "the system must handle English, Malay, and mixed-language text."),
    ('pb', "Scalability and maintainability: ", "the asynchronous, modular backend should handle concurrent users and allow independent component upgrades."),
    ('h3', 'Others Requirement'),
    ('p', "The system additionally requires a stable internet connection, a WhatsApp account linked "
          "to the Evolution API gateway, and the software and hardware resources listed in "
          "Section 2.4 of Chapter 2."),
    ('h2', 'Summary'),
    ('p', "This chapter analysed the current manual verification process and specified the data, "
          "functional, non-functional, and other requirements of RapidTruth. These requirements "
          "drive the system design presented in Chapter 4."),
]
rebuild_chapter("REQUIREMENT ANALYSIS", CH3)
print("Ch3: rebuilt (Problem Analysis + Requirement Analysis)")


# ═══════════════ CHAPTER 4: DESIGN (rebuild) ═══════════════
CH4 = [
    ('h2', 'Introduction'),
    ('p', "This chapter presents the design of RapidTruth. It describes the high-level system "
          "design (architecture, input/output, and database), the design of the AI components, and "
          "the software design of the individual modules."),
    ('h2', 'High-Level Design'),
    ('h3', 'System Architecture'),
    ('p', "RapidTruth adopts a three-layer architecture comprising an input layer (the Evolution "
          "API WhatsApp gateway), a processing layer (an asynchronous FastAPI backend orchestrating "
          "the input-processing, BERT classification, RAG retrieval, and FAISS virality services), "
          "and an output layer (the formatted reply). Figure 4.1 shows the overall architecture."),
    ('img', DIAG + r"\fig_rapidtruth_arch.png", 6.0),
    ('cap', 'Figure 4.1: RapidTruth System Architecture'),
    ('h3', 'Input and Output Design'),
    ('p', "The input design supports four message types: plain text, images, PDF documents, and "
          "article URLs. Non-text inputs are converted to text by the input-processing module "
          "before classification. The output is a single WhatsApp reply presenting the verdict "
          "(with an emoji indicator), the Truth Score, the evidence-based justification, an optional "
          "source link, and an optional virality alert, ending with the bilingual tagline 'Tidak "
          "Pasti Jangan Kongsi'. Figure 4.2 shows the end-to-end process flow from input to reply."),
    ('img', DIAG + r"\fig_rapidtruth_flow.png", 4.6),
    ('cap', 'Figure 4.2: RapidTruth Process Flow'),
    ('h3', 'Database Design'),
    ('p', "The system uses two PostgreSQL tables: verified_facts (the medical knowledge base for "
          "RAG) and message_log (the audit and virality record). The two tables are independent, as "
          "shown in the data model in Figure 4.3. Tables 4.1 and 4.2 give their schemas."),
    ('img', DIAG + r"\fig_erd.png", 5.6),
    ('cap', 'Figure 4.3: RapidTruth Data Model'),
    ('cap', 'Table 4.1: verified_facts Table Schema'),
    ('tbl', ["Column", "Type", "Description"], [
        ["id", "SERIAL", "Primary key"],
        ["content", "TEXT", "The verified medical fact"],
        ["source", "TEXT", "Authority (WHO, KKM, CDC, etc.)"],
        ["category", "TEXT", "Topic (heart-health, diabetes, etc.)"],
        ["language", "TEXT", "Language of the fact (en / ms)"],
        ["created_at", "TIMESTAMPTZ", "Record creation timestamp"],
    ]),
    ('cap', 'Table 4.2: message_log Table Schema'),
    ('tbl', ["Column", "Type", "Description"], [
        ["id", "SERIAL", "Primary key"],
        ["sender", "TEXT", "Sender identifier"],
        ["message_text", "TEXT", "Processed message text"],
        ["truth_score", "NUMERIC", "Truth Score (0-100)"],
        ["label", "TEXT", "Verdict (REAL/FAKE/UNCERTAIN)"],
        ["is_viral", "BOOLEAN", "Flagged as viral"],
        ["viral_count", "INTEGER", "Similar messages seen"],
        ["processed_at", "TIMESTAMPTZ", "Processing timestamp"],
    ]),
    ('h2', 'AI Component Design'),
    ('p', "The AI core of RapidTruth is a fine-tuned multilingual BERT classifier "
          "(bert-base-multilingual-cased). The model was fine-tuned on a dataset of 470 labelled "
          "health claims combining the CoAID COVID-19 misinformation dataset with a curated set of "
          "Malay and English health claims, including article-style examples so the model learns "
          "that legitimate health journalism is genuine."),
    ('p', "At inference, the input text is tokenised and passed through BERT, producing logits for "
          "the FAKE and REAL classes. A softmax converts these to probabilities. The Truth Score is "
          "the probability of the REAL class multiplied by 100, so a high score always indicates a "
          "credible claim. The verdict is REAL if the REAL probability is at least 0.6, FAKE if the "
          "FAKE probability is at least 0.6, and UNCERTAIN otherwise. The pseudo-code below "
          "summarises the classification logic:"),
    ('p', "    tokens = tokenizer(text)\n"
          "    logits = bert(tokens)\n"
          "    p_fake, p_real = softmax(logits)\n"
          "    truth_score = p_real * 100\n"
          "    if p_real >= 0.6: verdict = REAL\n"
          "    elif p_fake >= 0.6: verdict = FAKE\n"
          "    else: verdict = UNCERTAIN"),
    ('p', "The classification is complemented by two further AI components. The RAG module extracts "
          "medical keywords from the claim, performs a PostgreSQL full-text search over the "
          "verified_facts table, and returns the best-matching fact (falling back to keyword "
          "matching, then to a neutral advisory if no fact matches). The FAISS module embeds each "
          "message with a multilingual sentence-transformer and flags it as viral when its cosine "
          "similarity to a previously seen message exceeds 0.85."),
    ('h2', 'Software Design'),
    ('p', "The backend is organised into independent service modules, each responsible for one "
          "concern: a webhook router (message reception and de-duplication), a media service (OCR "
          "and PDF/URL extraction), a classifier service (BERT), a RAG service (evidence retrieval), "
          "a virality service (FAISS), and a WhatsApp service (reply delivery). This modular design "
          "allows each component to be developed, tested, and upgraded independently."),
    ('h2', 'Summary'),
    ('p', "This chapter presented the high-level design, database design, AI component design, and "
          "software design of RapidTruth. The implementation and evaluation of this design are "
          "reported in Chapter 5."),
]
rebuild_chapter("DESIGN", CH4)
print("Ch4: rebuilt (High-Level Design + AI Component Design + Software Design)")


# ═══════════════ CHAPTER 5: RESULTS AND DISCUSSION (rebuild) ═══════════════
CH5 = [
    ('h2', 'Introduction'),
    ('p', "This chapter presents the results obtained from implementing and testing RapidTruth. "
          "Testing was conducted in two phases: an evaluation of the AI techniques using standard "
          "classification metrics, and black-box testing of the functional requirements using a "
          "suite of test cases covering every supported input type."),
    ('h2', 'Evaluation of AI Techniques'),
    ('p', "The BERT classifier was fine-tuned for five epochs on the 470-sample dataset. The "
          "training loss decreased steadily from 0.47 in the first epoch to below 0.01, and the "
          "validation accuracy stabilised at approximately 95%. As this is an NLP classification "
          "task, the model is evaluated using accuracy, precision, recall, and F1-score, as "
          "recommended for machine-learning projects. Table 5.1 reports the final performance on "
          "the validation set."),
    ('cap', 'Table 5.1: BERT Classification Performance (Validation Set)'),
    ('tbl', ["Class", "Precision", "Recall", "F1-score", "Support"], [
        ["FAKE", "0.98", "0.91", "0.94", "45"],
        ["REAL", "0.92", "0.98", "0.95", "49"],
        ["Accuracy", "", "", "0.95", "94"],
        ["Macro avg", "0.95", "0.95", "0.95", "94"],
    ]),
    ('p', "The balanced precision and recall across both classes show that the model distinguishes "
          "fake from real health claims reliably. The high precision for the FAKE class is "
          "especially valuable, as it means the system rarely mislabels a genuine health message "
          "as fake."),
    ('h2', 'Testing of Functional Requirement'),
    ('p', "Each functional requirement was verified through black-box testing. Table 5.2 lists the "
          "test cases, their expected results, and their status."),
    ('cap', 'Table 5.2: Functional Test Cases and Results'),
    ('tbl', ["ID", "Test Case", "Expected Result", "Status"], [
        ["T1", "Known fake Malay health claim (text)", "Verdict FAKE, low Truth Score", "Pass"],
        ["T2", "Legitimate health article (text)", "Verdict REAL, high Truth Score", "Pass"],
        ["T3", "Image of a health claim", "Text extracted via OCR, verdict returned", "Pass"],
        ["T4", "PDF document", "Text extracted via PyMuPDF, verdict returned", "Pass"],
        ["T5", "Message containing an article URL", "Article fetched, verdict + source link", "Pass"],
        ["T6", "Non-health message", "Neutral 'no evidence' response", "Pass"],
        ["T7", "Duplicate webhook event", "Message processed only once", "Pass"],
        ["T8", "Previously seen claim resent", "Virality alert raised", "Pass"],
    ]),
    ('p', "All eight test cases passed. The system correctly classified claims across all four "
          "input types, retrieved relevant evidence for in-domain queries, returned a neutral "
          "response for out-of-domain messages, suppressed duplicate replies, and raised virality "
          "alerts for repeated claims. Compared with the existing platforms reviewed in Chapter 2, "
          "RapidTruth is the only solution that combines WhatsApp-native access, health-domain "
          "focus, bilingual classification, a quantitative Truth Score, evidence retrieval, and "
          "virality tracking in one automated system."),
    ('h2', 'Summary'),
    ('p', "This chapter reported the evaluation of the AI techniques (approximately 95% accuracy) "
          "and the successful functional testing of RapidTruth across all input types. The "
          "conclusions are drawn in Chapter 6."),
]
rebuild_chapter("RESULTS AND DISCUSSION", CH5)
print("Ch5: rebuilt (Evaluation of AI Techniques + Functional Testing)")


# ═══════════════ CHAPTER 6: CONCLUSION (rebuild) ═══════════════
CH6 = [
    ('h2', 'Observation on Weaknesses and Strengths'),
    ('p', "RapidTruth demonstrates several clear strengths. It delivers health misinformation "
          "verification directly within WhatsApp, requires no app installation, supports English "
          "and Malay, and returns an evidence-based verdict with a Truth Score in seconds. The "
          "fine-tuned BERT model achieved approximately 95% accuracy, and the system uniquely "
          "combines classification, evidence retrieval, and virality tracking while accepting text, "
          "image, PDF, and URL inputs. These strengths directly fulfil the objectives set in "
          "Chapter 1."),
    ('p', "The project also has weaknesses. It currently operates in a test configuration on a "
          "personal WhatsApp number rather than a dedicated production number. The training data "
          "remains weighted towards COVID-19 content, which can reduce confidence on other health "
          "topics. Evidence retrieval relies on keyword-based full-text search rather than semantic "
          "vector search, so heavily paraphrased claims may occasionally miss a relevant fact, and "
          "the accuracy of media verification depends on the quality of the OCR and article "
          "extraction."),
    ('h2', 'Propositions for Improvement'),
    ('p', "Several improvements are proposed. First, the RAG module can be upgraded to semantic "
          "retrieval using pgvector embeddings, allowing it to match paraphrased claims more "
          "robustly than keyword search. Second, the training dataset can be expanded with a "
          "larger and more balanced collection of Malay health claims across many topics to improve "
          "generalisation beyond COVID-19. Third, the system can be migrated to a dedicated "
          "WhatsApp Business number for public deployment, accompanied by an administrative "
          "dashboard for monitoring usage and updating the verified-facts database. Finally, "
          "support for additional Malaysian languages such as Mandarin and Tamil would broaden the "
          "system's reach."),
    ('h2', 'Project Contribution'),
    ('p', "RapidTruth contributes a practical, accessible tool for protecting Malaysian WhatsApp "
          "users from dangerous health misinformation, benefiting the general public, health "
          "authorities such as the Ministry of Health (KKM), and the wider effort against digital "
          "misinformation. For the university and faculty, the project demonstrates the integration "
          "of fine-tuned BERT, retrieval-augmented evidence, and similarity-based virality tracking "
          "in a single bilingual, multimodal system, and provides a reusable foundation for future "
          "research. The user guide for operating the system is provided in the Appendices."),
    ('h2', 'Summary'),
    ('p', "This project set out to design, implement, and evaluate a WhatsApp-based health "
          "misinformation fact-checker for Malaysia. The objectives have been met: a bilingual "
          "BERT-based classification pipeline was designed and achieved approximately 95% accuracy, "
          "a WhatsApp interface was implemented through the Evolution API, and the system was "
          "evaluated and shown to distinguish fake from real health claims while providing relevant "
          "evidence. RapidTruth therefore meets its objectives conclusively and offers a solid "
          "basis for future enhancement and public deployment."),
]
rebuild_chapter("CONCLUSION", CH6)
print("Ch6: rebuilt (Weaknesses/Strengths, Propositions, Contribution, Summary)")


# ═══════════════ REFERENCES: replace placeholders with 20+ Harvard refs ═══════════════
ref_h1 = find_h1("REFERENCES")
# find the section-break anchor after references (before APPENDICES)
ref_anchor, sib = None, ref_h1.getnext()
region = []
while sib is not None and not is_h1(sib):
    region.append(sib)
    if has_sect(sib): ref_anchor = sib
    sib = sib.getnext()
# delete existing reference paragraphs (Body Text 3 etc.) except the sect anchor
for el in region:
    if el is not ref_anchor:
        el.getparent().remove(el)
clear_runs(ref_anchor)

REFS = [
    "Ahmed, H., Traore, I. and Saad, S., 2017. Detection of online fake news using N-gram analysis and machine learning techniques. In: Intelligent, Secure, and Dependable Systems in Distributed and Cloud Environments. Cham: Springer, pp.127-138.",
    "Barbaresi, A., 2021. Trafilatura: A web scraping library and command-line tool for text discovery and extraction. In: Proceedings of the 59th Annual Meeting of the ACL: System Demonstrations, pp.122-131.",
    "Conneau, A., Khandelwal, K., Goyal, N., Chaudhary, V., Wenzek, G., Guzman, F., Grave, E., Ott, M., Zettlemoyer, L. and Stoyanov, V., 2020. Unsupervised cross-lingual representation learning at scale. In: Proceedings of the 58th Annual Meeting of the ACL, pp.8440-8451.",
    "Cui, L. and Lee, D., 2020. CoAID: COVID-19 Healthcare Misinformation Dataset. arXiv preprint arXiv:2006.00885.",
    "Devlin, J., Chang, M.W., Lee, K. and Toutanova, K., 2019. BERT: Pre-training of deep bidirectional transformers for language understanding. In: Proceedings of NAACL-HLT 2019, pp.4171-4186.",
    "Johnson, J., Douze, M. and Jegou, H., 2019. Billion-scale similarity search with GPUs. IEEE Transactions on Big Data, 7(3), pp.535-547.",
    "Kaliyar, R.K., Goswami, A. and Narang, P., 2021. FakeBERT: Fake news detection in social media with a BERT-based deep learning approach. Multimedia Tools and Applications, 80(8), pp.11765-11788.",
    "Karimi, H. and Tang, J., 2019. Learning hierarchical discourse-level structure for fake news detection. In: Proceedings of NAACL-HLT 2019, pp.3432-3442.",
    "Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Kuttler, H., Lewis, M., Yih, W., Rocktaschel, T., Riedel, S. and Kiela, D., 2020. Retrieval-augmented generation for knowledge-intensive NLP tasks. In: Advances in Neural Information Processing Systems 33, pp.9459-9474.",
    "Malaysian Communications and Multimedia Commission (MCMC), 2023. Sebenarnya.my: National fact-checking portal. [online] Available at: <https://sebenarnya.my> [Accessed 2025].",
    "Ministry of Health Malaysia (KKM), 2022. Health information and myth-busting resources. [online] Available at: <https://www.moh.gov.my> [Accessed 2025].",
    "Nakamura, K., Levy, S. and Wang, W.Y., 2020. Fakeddit: A new multimodal benchmark dataset for fine-grained fake news detection. In: Proceedings of the 12th Language Resources and Evaluation Conference (LREC), pp.6149-6157.",
    "Patwa, P., Sharma, S., Pykl, S., Guptha, V., Kumari, G., Akhtar, M.S., Ekbal, A., Das, A. and Chakraborty, T., 2021. Fighting an infodemic: COVID-19 fake news dataset. In: Combating Online Hostile Posts in Regional Languages during Emergency Situation (CONSTRAINT). Cham: Springer, pp.21-29.",
    "Pires, T., Schlinger, E. and Garrette, D., 2019. How multilingual is multilingual BERT? In: Proceedings of the 57th Annual Meeting of the ACL, pp.4996-5001.",
    "Reimers, N. and Gurevych, I., 2019. Sentence-BERT: Sentence embeddings using Siamese BERT-networks. In: Proceedings of EMNLP-IJCNLP 2019, pp.3982-3992.",
    "Shu, K., Sliva, A., Wang, S., Tang, J. and Liu, H., 2017. Fake news detection on social media: A data mining perspective. ACM SIGKDD Explorations Newsletter, 19(1), pp.22-36.",
    "Smith, R., 2007. An overview of the Tesseract OCR engine. In: Proceedings of the 9th International Conference on Document Analysis and Recognition (ICDAR), pp.629-633.",
    "Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, L. and Polosukhin, I., 2017. Attention is all you need. In: Advances in Neural Information Processing Systems 30, pp.5998-6008.",
    "Wang, W.Y., 2017. 'Liar, liar pants on fire': A new benchmark dataset for fake news detection. In: Proceedings of the 55th Annual Meeting of the ACL, pp.422-426.",
    "World Health Organization, 2020. Managing the COVID-19 infodemic: Promoting healthy behaviours and mitigating the harm from misinformation and disinformation. [online] Geneva: WHO. Available at: <https://www.who.int> [Accessed 2025].",
    "Zhou, X. and Zafarani, R., 2020. A survey of fake news: Fundamental theories, detection methods, and opportunities. ACM Computing Surveys, 53(5), pp.1-40.",
    "Sebastiani, F., 2002. Machine learning in automated text categorization. ACM Computing Surveys, 34(1), pp.1-47.",
]
for r in REFS:
    ref_anchor.addprevious(P('Body Text 3', [(r, False)]))
print("References: inserted", len(REFS), "Harvard references")

doc.save(PATH)
print("\nSAVED. images:", len(doc.inline_shapes), "paras:", len(doc.paragraphs), "tables:", len(doc.tables))
