# -*- coding: utf-8 -*-
"""Insert the User Acceptance Study (Pilot) subsection into Chapter 5, before CONCLUSION."""
import docx
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

PATH = r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
DIA = r"C:\Users\Admin\Documents\RapidTruth\diagrams"

d = docx.Document(PATH)

# --- find the CONCLUSION Heading 1 to insert before ---
ref = None
for p in d.paragraphs:
    if p.style.name.startswith("Heading 1") and p.text.strip().upper().startswith("CONCLUSION"):
        ref = p
        break
if ref is None:
    raise SystemExit("CONCLUSION heading not found")

def style_or_none(name):
    try:
        _ = d.styles[name]; return name
    except KeyError:
        return None

BODY = style_or_none("Body Text") or "Normal"
CAP = style_or_none("Caption") or "Normal"
H2 = "Heading 2"

def add_para_before(text="", style=None):
    new_p = OxmlElement("w:p")
    ref._p.addprevious(new_p)
    par = Paragraph(new_p, ref._parent)
    if style:
        try: par.style = style
        except Exception: pass
    if text:
        par.add_run(text)
    return par

def add_image_before(img, width_in=6.0, caption=None):
    par = add_para_before(style=None)
    par.alignment = 1  # center
    run = par.add_run()
    run.add_picture(img, width=Inches(width_in))
    if caption:
        add_para_before(caption, CAP)

def add_table_before(rows, header_bold=True):
    tbl = d.add_table(rows=len(rows), cols=len(rows[0]))
    try: tbl.style = "Table Grid"
    except Exception: pass
    ref._p.addprevious(tbl._tbl)  # move before conclusion
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            cell = tbl.cell(i, j)
            cell.text = str(val)
            for pp in cell.paragraphs:
                for rr in pp.runs:
                    rr.font.size = Pt(10)
                    if i == 0 and header_bold:
                        rr.font.bold = True
    return tbl

# ================= CONTENT =================
add_para_before("User Acceptance Study (Pilot)", H2)

add_para_before(
    "To complement the offline model evaluation, a pilot user acceptance study was "
    "conducted with 10 participants who interacted with the deployed system running the "
    "combined model (M3). Each participant checked six health messages, recorded their own "
    "judgement of each message before consulting the bot, noted the verdict returned by the "
    "bot, and finally rated the system across six constructs on a five-point Likert scale "
    "(1 = Strongly Disagree, 5 = Strongly Agree). Given the small sample size (n = 10), the "
    "findings are indicative rather than statistically conclusive, and a larger-scale study "
    "is identified as future work.", BODY)

add_para_before(
    "The participant profile is shown in Figure 5.1. Half of the participants were aged 18–24 "
    "(50%), with the remainder distributed across 25–34 (20%), 35–44 (20%) and 45 and above "
    "(10%). In terms of language, 50% mainly used Malay on WhatsApp, 30% English and 20% both, "
    "which is consistent with the bilingual target users of RapidTruth.", BODY)
add_image_before(f"{DIA}/us_fig1_demographics.png", 6.0, "Figure 5.1: Participant demographics (n = 10).")

add_para_before(
    "Before consulting the bot, participants were frequently uncertain about the claims. For "
    "several messages the most common response was \u201cNot sure\u201d \u2014 for example, 6 of "
    "10 participants for Message 6 and 5 of 10 for Message 4 (Figure 5.2). This confirms that "
    "ordinary users often struggle to judge the truthfulness of health messages unaided, which "
    "motivates the need for an automated fact-checker.", BODY)
add_image_before(f"{DIA}/us_fig2_guess.png", 6.0, "Figure 5.2: Participants' own judgement of each message before using the bot.")

add_para_before(
    "After forwarding each message to the bot, participants recorded the verdict returned. As "
    "shown in Figure 5.3, the bot produced a decisive REAL or FAKE verdict for almost every "
    "message, with only a single \u201cUncertain\u201d verdict recorded across all six messages. "
    "This decisiveness contrasts with the participants' own uncertainty in Figure 5.2, "
    "illustrating the value the tool adds.", BODY)
add_image_before(f"{DIA}/us_fig3_botsaid.png", 6.0, "Figure 5.3: Verdict returned by the bot, as recorded by participants.")

add_para_before(
    "Participants were also asked whether they would still share each message after checking it "
    "(Figure 5.4). Willingness to share remained relatively high across most messages (between "
    "7 and 10 of 10). This suggests that presenting a verdict alone does not automatically "
    "discourage sharing, and points to a useful direction for future work \u2014 for example, "
    "stronger visual warning cues on messages flagged as FAKE.", BODY)
add_image_before(f"{DIA}/us_fig4_share.png", 6.0, "Figure 5.4: Participants' willingness to share each message after checking.")

add_para_before(
    "Finally, participants rated the system across six constructs. The results were strongly "
    "positive: no participant selected \u201cDisagree\u201d or \u201cStrongly Disagree\u201d on "
    "any item. Table 5.3 summarises the mean rating and the proportion of participants who "
    "agreed or strongly agreed for each construct, and Figure 5.5 visualises the construct means.",
    BODY)

# Table caption ABOVE the table (per supervisor's comment)
add_para_before("Table 5.3: Mean participant ratings by construct (n = 10).", CAP)
add_table_before([
    ["Construct", "Mean rating (1\u20135)", "Agreement (% Agree / Strongly Agree)"],
    ["Accuracy", "4.25", "95%"],
    ["Trust", "4.20", "85%"],
    ["Evidence", "4.20", "95%"],
    ["Ease of use", "4.20", "95%"],
    ["UI / UX", "4.30", "100%"],
    ["Overall satisfaction", "4.50", "100%"],
])

add_image_before(f"{DIA}/us_fig5_likert.png", 6.0, "Figure 5.5: Mean participant ratings by construct.")

add_para_before(
    "Construct means ranged from 4.20 to 4.50 on the five-point scale. Overall satisfaction was "
    "highest at 4.50, and UI/UX achieved unanimous agreement (100%). Perceived accuracy averaged "
    "4.25 with 95% agreement, and trust averaged 4.20. Overall, the pilot indicates that users "
    "found RapidTruth accurate, trustworthy and easy to use, supporting the offline finding that "
    "the combined model provides a reliable bilingual fact-checking experience for Malaysian "
    "health messages.", BODY)

d.save(PATH)
print("Inserted User Acceptance Study subsection into", PATH)
