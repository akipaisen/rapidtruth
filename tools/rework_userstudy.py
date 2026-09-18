# -*- coding: utf-8 -*-
"""Item 3: replace 'User Acceptance Study (Pilot)' with an aggregated 'User Experience' section."""
import docx
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.opc.constants import RELATIONSHIP_TYPE as RT

PATH=r"C:\Users\Admin\Documents\RapidTruth_PSM2_Report.docx"
DIA=r"C:\Users\Admin\Documents\RapidTruth\diagrams"
URL="https://docs.google.com/spreadsheets/d/1Wh7aG8KiGz_DteesU56TuiJ9v4AYvddztynVF7s-d94/edit?resourcekey=&gid=580669170#gid=580669170"
d=docx.Document(PATH)

def style_ok(n):
    try: d.styles[n]; return n
    except KeyError: return "Normal"
BODY=style_ok("Body Text"); CAP=style_ok("Caption"); H2="Heading 2"

# --- find old section heading and the following Ch5 Summary ---
paras=d.paragraphs
start=None; summary=None
for i,p in enumerate(paras):
    if p.style.name.startswith("Heading 2") and p.text.strip()=="User Acceptance Study (Pilot)":
        start=p
        for q in paras[i+1:]:
            if q.style.name.startswith("Heading 2") and q.text.strip()=="Summary":
                summary=q; break
        break
if start is None or summary is None:
    raise SystemExit("section or following Summary not found")

# --- delete everything from start heading up to (not incl) summary ---
body=d.element.body
def between(a,b):
    out=[]; cur=a.getnext()
    out.append(a)
    e=a.getnext()
    while e is not None and e is not b:
        out.append(e); e=e.getnext()
    return out
for el in between(start._p, summary._p):
    el.getparent().remove(el)

ref=summary._p  # insert everything before this

def para_before(text="",style=None):
    np=OxmlElement("w:p"); ref.addprevious(np); par=Paragraph(np,summary._parent)
    if style:
        try: par.style=style
        except Exception: pass
    if text: par.add_run(text)
    return par
def img_before(img,w,caption):
    par=para_before(style=None); par.alignment=1
    par.add_run().add_picture(img,width=Inches(w))
    if caption: para_before(caption,CAP)
def table_before(rows):
    tbl=d.add_table(rows=len(rows),cols=len(rows[0]))
    try: tbl.style="Table Grid"
    except Exception: pass
    ref.addprevious(tbl._tbl)
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            c=tbl.cell(i,j); c.text=str(v)
            for pp in c.paragraphs:
                for rr in pp.runs:
                    rr.font.size=Pt(10)
                    if i==0: rr.font.bold=True
def hyperlink(par,url,text):
    rid=par.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=OxmlElement("w:hyperlink"); h.set(qn("r:id"),rid)
    r=OxmlElement("w:r"); rp=OxmlElement("w:rPr")
    col=OxmlElement("w:color");col.set(qn("w:val"),"0563C1");rp.append(col)
    u=OxmlElement("w:u");u.set(qn("w:val"),"single");rp.append(u)
    sz=OxmlElement("w:sz");sz.set(qn("w:val"),"20");rp.append(sz)
    r.append(rp); t=OxmlElement("w:t");t.text=text;t.set(qn("xml:space"),"preserve");r.append(t)
    h.append(r); par._p.append(h)

# ================= NEW "User Experience" SECTION =================
para_before("User Experience", H2)

para_before(
 "To complement the offline model evaluation, a small user-experience study was conducted with "
 "10 participants who used the deployed system running the combined model (M3). Each participant "
 "checked six health messages of their own choosing and, for each, recorded their own judgement "
 "before using the bot, the verdict the bot returned, and whether they would still share the "
 "message afterwards. Because participants selected their own messages, there is no shared "
 "ground truth across participants; the responses are therefore reported in aggregate "
 "(10 participants \u00d7 6 messages = 60 message-checks) rather than per message. Given the small "
 "sample, the findings are indicative of user experience rather than a formal accuracy measure. "
 "The complete raw responses are provided in Appendix C.", BODY)

para_before("Half of the participants were aged 18\u201324 (50%), with the remainder across 25\u201334 "
 "(20%), 35\u201344 (20%) and 45 and above (10%). In terms of language, 50% mainly used Malay on "
 "WhatsApp, 30% English and 20% both, matching the bilingual target users (Figure 5.1).", BODY)
img_before(f"{DIA}/ux_demo.png",6.0,"Figure 5.1: Participant demographics (n = 10): (a) Age Range; (b) Main WhatsApp Language.")

para_before("Aggregating all 60 message-checks, participants were frequently unsure of a message before "
 "consulting the bot: 41.7% answered \u201cNot sure\u201d, 41.7% guessed \u201cFalse\u201d and only "
 "16.7% \u201cTrue\u201d (Figure 5.2). This confirms that ordinary users often cannot confidently "
 "judge health messages on their own.", BODY)
img_before(f"{DIA}/ux_before.png",4.4,"Figure 5.2: Participants' own judgement of the messages before using the bot (aggregated, n = 60).")

para_before("After forwarding each message to the bot, the recorded verdicts were decisive: 58.3% FAKE, "
 "40.0% REAL and only 1.7% UNCERTAIN (Figure 5.3). The key observation is the drop in uncertainty: "
 "whereas 41.7% of participants were unsure beforehand, the bot returned a clear REAL or FAKE "
 "verdict in over 98% of cases. In other words, the tool helped users move from \u201cnot sure\u201d "
 "to a definite answer, which is its main user-experience benefit. Because participants used their "
 "own messages, no ground-truth accuracy can be computed from this study; classification accuracy "
 "is measured separately by the offline experiment in Section 5.6.", BODY)
img_before(f"{DIA}/ux_bot.png",4.4,"Figure 5.3: Verdict returned by the bot (aggregated, n = 60).")

para_before("Participants were also asked whether they would still share each message after checking it. "
 "Overall, 81.7% said yes and 18.3% said no (Figure 5.4). The relatively high willingness to share "
 "suggests that presenting a verdict alone does not fully deter sharing, indicating a direction for "
 "future work such as stronger warning cues on messages flagged FAKE.", BODY)
img_before(f"{DIA}/ux_share.png",4.4,"Figure 5.4: Participants' willingness to share a message after checking (aggregated, n = 60).")

para_before("Participants also rated the system on a five-point Likert scale (1 = Strongly Disagree, "
 "5 = Strongly Agree) across six constructs. No participant selected \u201cDisagree\u201d or "
 "\u201cStrongly Disagree\u201d on any item. Each construct is measured by two statements (except "
 "Overall Satisfaction, a single item); the construct mean is the average of its statements' means "
 "\u2014 for example, Accuracy = (4.2 + 4.3) / 2 = 4.25. The results are summarised in Table 5.5 and "
 "Figure 5.5.", BODY)
para_before("Table 5.5: Mean participant ratings by construct (n = 10).", CAP)
table_before([
 ["Construct","Mean rating (1\u20135)","Agreement (% Agree / Strongly Agree)"],
 ["Accuracy","4.25","95%"],["Trust","4.20","85%"],["Evidence","4.20","95%"],
 ["Ease of use","4.20","95%"],["UI / UX","4.30","100%"],["Overall satisfaction","4.50","100%"],
])
img_before(f"{DIA}/ux_likert.png",6.0,"Figure 5.5: Mean participant ratings by construct.")

para_before("Construct means ranged from 4.20 to 4.50, with Overall Satisfaction highest at 4.50 and "
 "unanimous agreement (100%) on UI/UX. Overall, participants found RapidTruth easy to use and "
 "helpful for deciding whether a health message is trustworthy.", BODY)
cp=para_before("The complete anonymised responses are available in the study\u2019s Google Forms "
 "response spreadsheet: ", BODY)
for r in cp.runs: r.italic=True; r.font.size=Pt(10)
hyperlink(cp,URL,"Google Sheets \u2014 RapidTruth User Study responses")
tail=cp.add_run(" (accessed 13 September 2026)."); tail.italic=True; tail.font.size=Pt(10)

d.save(PATH)
print("User Experience section rebuilt")
