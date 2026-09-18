# -*- coding: utf-8 -*-
"""Item 5: rebuild the report Appendices: A Test Plan+Briefing, B Questionnaire,
C Raw Results, D User Manual, E Setup (dev), F Dataset Sample."""
import docx
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
d=docx.Document(PATH)

def style_ok(n):
    try: d.styles[n]; return n
    except KeyError: return "Normal"
BODY=style_ok("Body Text")

# --- delete everything after APPENDICES heading ---
appx=None
for p in d.paragraphs:
    if p.style.name.startswith("Heading 1") and p.text.strip().upper().startswith("APPEND"):
        appx=p; break
el=appx._p.getnext()
while el is not None:
    nxt=el.getnext(); el.getparent().remove(el); el=nxt

def title(text):
    p=d.add_paragraph(); pf=p.paragraph_format; pf.space_before=Pt(14); pf.space_after=Pt(6)
    r=p.add_run(text); r.bold=True; r.font.size=Pt(13)
def sub(text):
    p=d.add_paragraph(); pf=p.paragraph_format; pf.space_before=Pt(8); pf.space_after=Pt(3)
    r=p.add_run(text); r.bold=True; r.font.size=Pt(11)
def body(text):
    p=d.add_paragraph();
    try: p.style=BODY
    except Exception: pass
    p.paragraph_format.space_after=Pt(6); p.add_run(text); return p
def bullets(items):
    for it in items:
        p=d.add_paragraph(); p.paragraph_format.space_after=Pt(2)
        p.paragraph_format.left_indent=Pt(18); p.add_run("•  "+it)
def steps(items):
    for i,it in enumerate(items,1):
        p=d.add_paragraph(); p.paragraph_format.space_after=Pt(2); p.add_run(f"{i}. {it}")
def table(rows, widths=None):
    t=d.add_table(rows=len(rows),cols=len(rows[0]))
    try: t.style="Table Grid"
    except Exception: pass
    for i,rw in enumerate(rows):
        for j,v in enumerate(rw):
            c=t.cell(i,j); c.text=str(v)
            for pp in c.paragraphs:
                for r in pp.runs:
                    r.font.size=Pt(10)
                    if i==0: r.font.bold=True
            if i==0:
                tcPr=c._tc.get_or_add_tcPr(); shd=OxmlElement("w:shd")
                shd.set(qn("w:val"),"clear"); shd.set(qn("w:fill"),"D9D9D9"); tcPr.append(shd)
    # repeat header
    trPr=t.rows[0]._tr.get_or_add_trPr()
    th=OxmlElement("w:tblHeader"); th.set(qn("w:val"),"true"); trPr.append(th)
    return t
def cap(text):
    p=d.add_paragraph(); p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(2)
    r=p.add_run(text); r.italic=True; r.font.size=Pt(10)

# ============ APPENDIX A ============
title("Appendix A: Test Plan and Participant Briefing")
sub("A.1  Objective")
body("The objective of the test is to evaluate the user experience of the RapidTruth WhatsApp bot "
 "with real users \u2014 how accurate, trustworthy and easy to use it feels \u2014 rather than to "
 "measure raw classification accuracy, which is evaluated offline in Chapter 5.")
sub("A.2  Participants")
body("Ten (10) participants were recruited as a convenience sample of bilingual WhatsApp users. The "
 "target profile is ordinary users who receive health messages on WhatsApp, across a range of ages "
 "and language preferences (Malay, English, or both).")
sub("A.3  Test Tasks")
body("Each participant checks six (6) health messages of their own choosing, covering the input types "
 "the bot supports where possible (text, image, PDF and link). For each message the participant: "
 "(1) records their own guess \u2014 True / False / Not sure \u2014 before using the bot; (2) forwards "
 "the message to the bot and reads the reply; and (3) records the bot's verdict and whether they would "
 "still share the message.")
sub("A.4  Procedure")
steps(["The facilitator briefs the participant using the briefing sheet (A.5) and shares the bot "
       "number and questionnaire link.",
       "The participant checks the six messages, one at a time, following A.3.",
       "The participant completes the online questionnaire (Appendix B).",
       "Responses are collected anonymously in a Google Forms spreadsheet (Appendix C)."])
sub("A.5  Participant Briefing Sheet")
body("Thank you for helping test RapidTruth, a WhatsApp bot that checks whether a health message is "
 "likely real or fake. This is not a test of you \u2014 there are no right or wrong answers. The "
 "session takes about 10\u201315 minutes: choose six health messages you have seen, decide for "
 "yourself whether each is true before checking, then send each to the bot and note the result, and "
 "finally fill in the short questionnaire. Participation is voluntary and all responses are anonymous.")

# ============ APPENDIX B ============
title("Appendix B: User-Experience Questionnaire")
body("The questionnaire was administered online through Google Forms. Part 1 collects participant "
 "details, Part 2 records the per-message test, Part 3 contains eleven Likert-scale rating statements, "
 "and Part 4 collects open feedback.")
sub("Part 1 \u2014 Participant Details")
bullets(["Participant ID (completed by facilitator)",
         "Age range: 18\u201324 / 25\u201334 / 35\u201344 / 45+",
         "Main WhatsApp language: Malay / English / Both"])
sub("Part 2 \u2014 The Test (recorded for each of the six messages)")
bullets(["(a) Your own guess before using the bot: True / False / Not sure",
         "(b) The verdict the bot returned: Real / Fake / Uncertain",
         "(c) Would you share the message after checking: Yes / No"])
sub("Part 3 \u2014 Rating Statements (1 = Strongly Disagree \u2026 5 = Strongly Agree)")
table([["#","Construct","Statement"],
 ["Q1","Accuracy","The bot's verdicts matched what was actually true or false."],
 ["Q2","Accuracy","The Truth Score reflected how true or false each claim really was."],
 ["Q3","Trust","I would trust this bot before sharing a health message."],
 ["Q4","Trust","I would recommend this bot to my family or friends."],
 ["Q5","Evidence","The evidence / explanation the bot gave was helpful."],
 ["Q6","Evidence","The evidence was relevant to the message I sent."],
 ["Q7","Ease of use","It was easy to send a message and get a result."],
 ["Q8","Ease of use","The bot's reply was easy to understand."],
 ["Q9","UI / UX","The reply was well laid out and clear to read."],
 ["Q10","UI / UX","The bot responded quickly enough."],
 ["Q11","Overall","Overall, I am satisfied with this fact-checking bot."]])
sub("Part 4 \u2014 Open Feedback")
bullets(["What did you like most about the bot?",
         "What was confusing or could be improved?",
         "Did the bot change your mind about any message? Which one, and why?"])

# ============ APPENDIX C ============
title("Appendix C: Raw User-Experience Results")
body("The aggregated responses from the ten participants are reported below. Because each participant "
 "chose their own six messages (60 message-checks in total), Part 2 results are aggregated rather than "
 "reported per message.")
cap("Table C.1: Participant demographics (n = 10).")
table([["Attribute","Categories (count)"],
 ["Age range","18\u201324 (5), 25\u201334 (2), 35\u201344 (2), 45+ (1)"],
 ["Main WhatsApp language","Malay (5), English (3), Both (2)"]])
cap("Table C.2: Aggregated Part 2 responses (n = 60 message-checks).")
table([["Question","Category","Count","Percentage"],
 ["(a) Own guess before bot","True","10","16.7%"],
 ["","False","25","41.7%"],
 ["","Not sure","25","41.7%"],
 ["(b) Bot verdict","Real","24","40.0%"],
 ["","Fake","35","58.3%"],
 ["","Uncertain","1","1.7%"],
 ["(c) Would share after checking","Yes","49","81.7%"],
 ["","No","11","18.3%"]])
cap("Table C.3: Aggregated Part 3 Likert ratings (n = 10).")
table([["Construct","Mean (1\u20135)","Agreement (% Agree / Strongly Agree)"],
 ["Accuracy","4.25","95%"],["Trust","4.20","85%"],["Evidence","4.20","95%"],
 ["Ease of use","4.20","95%"],["UI / UX","4.30","100%"],["Overall satisfaction","4.50","100%"]])

# ============ APPENDIX D ============
title("Appendix D: User Manual")
sub("D.1  Introduction")
body("RapidTruth is a WhatsApp bot that helps a user check whether a health message is trustworthy. "
 "No app installation is required \u2014 the user simply sends a message to the bot in WhatsApp and "
 "receives a verdict, a Truth Score and supporting evidence within seconds, in Malay or English.")
sub("D.2  Getting Started")
steps(["Save the RapidTruth bot number in the phone contacts.",
       "Open WhatsApp and start a chat with that contact.",
       "Send the first message \u2014 no sign-up or login is required."])
sub("D.3  Sending a Message to Check")
table([["To check\u2026","What to do"],
 ["A text claim","Type or forward the message text and send it."],
 ["A screenshot / poster","Send the image; the bot extracts the text (OCR)."],
 ["A PDF document","Attach and send the PDF; the bot reads the document text."],
 ["A news / article link","Paste the URL; the bot fetches and checks the article."]])
sub("D.4  Understanding the Reply")
table([["Part","Meaning"],
 ["Verdict","REAL (likely true), FAKE (likely false), or UNCERTAIN (not confident \u2014 verify with an official source)."],
 ["Truth Score","0\u2013100; a high score means the claim looks credible, a low score means it looks false."],
 ["Evidence","A short supporting fact from a verified source (e.g. WHO / KKM), or a safe advisory if none matches."]])
sub("D.5  Tips")
bullets(["Send one claim at a time for the clearest result.",
         "For images, make sure the text is readable and not blurry.",
         "If the verdict is UNCERTAIN, treat the message with caution and verify with KKM or WHO.",
         "A low Truth Score is a warning sign \u2014 do not forward the message."])

# ============ APPENDIX E ============
title("Appendix E: System Setup and Installation (Developer Guide)")
body("The system runs via Docker (PostgreSQL and the WhatsApp gateway) with a FastAPI backend. The "
 "full source code, dataset and database dump are available in the project repository; the README "
 "provides the same steps for developers.")
steps(["Start infrastructure: docker compose up postgres -d",
       "Configure environment: copy .env.example to .env and set WHATSAPP_PROVIDER, the Cloud API token, phone number ID and verify token.",
       "Install dependencies: pip install -r requirements.txt",
       "Run the app: uvicorn app.main:app --port 8000 (health check at /health).",
       "Connect WhatsApp: register the webhook URL in the Meta app and subscribe to the messages field.",
       "Build data and train: python ml/build_experiment_data.py, then python ml/experiment.py"])

# ============ APPENDIX F ============
title("Appendix F: Dataset Sample")
body("Table F.1 shows representative examples from the tagged dataset, drawn from each of the three "
 "sources, with their detected language and label.")
cap("Table F.1: Representative sample of the tagged dataset.")
table([["Source","Claim (excerpt)","Language","Label"],
 ["CoAID","Drinking bleach kills the coronavirus.","English","FAKE"],
 ["CoAID","Regular handwashing with soap reduces infection risk.","English","REAL"],
 ["Sebenarnya.my","Dakwaan vaksin mempunyai cip ID.","Malay","FAKE"],
 ["Sebenarnya.my","Minum air rebusan bawang putih membunuh virus COVID-19.","Malay","FAKE"],
 ["Curated","Bersenam 30 minit sehari mengurangkan risiko penyakit jantung.","Malay","REAL"],
 ["Curated","Vitamin C high doses cure COVID-19 completely.","English","FAKE"]])

d.save(PATH)
print("appendices rebuilt (A-F)")
