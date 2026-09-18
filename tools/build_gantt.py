# -*- coding: utf-8 -*-
"""RapidTruth Gantt chart: Agile phases across PSM1 + PSM2, milestones as triangles."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
OUT=r"C:\Users\Admin\Documents\RapidTruth\diagrams\gantt.png"
TEAL="#0F766E"; TEAL2="#5EAAA1"; INK="#14201E"; AMBER="#B45309"

# phases top->bottom
phases=["Planning","Requirement Analysis","Design","Implementation",
        "Testing & Evaluation","Deployment & Documentation"]
# (phase_index, start_week, end_week, semester)  weeks 1-14 each semester
psm1=[(0,1,3),(1,2,5),(2,4,7),(3,6,11),(4,10,13),(5,12,14)]
psm2=[(0,1,2),(1,1,3),(2,2,4),(3,3,10),(4,8,12),(5,11,14)]
milestones_p1=[(3,"Proposal"),(13,"PSM1 Report"),(14,"PSM1 Present.")]
milestones_p2=[(7,"Mid Progress"),(13,"Final Present."),(14,"PSM2 Report")]

fig,ax=plt.subplots(figsize=(9.2,4.2))
Y={p:len(phases)-1-i for i,p in enumerate(phases)}
h=0.55
# PSM1 (weeks 1-14), PSM2 (weeks 15-28 => offset 14)
def draw(bars,offset,color):
    for pi,s,e in bars:
        ax.barh(Y[phases[pi]], (e-s+1), left=s+offset-1, height=h,
                color=color, edgecolor=INK, linewidth=0.6)
draw(psm1,0,TEAL); draw(psm2,14,TEAL2)

# divider PSM1|PSM2
ax.axvline(14, color="#888", ls="--", lw=1)
ax.text(7, len(phases)-0.25, "PSM 1", ha="center", fontsize=11, fontweight="bold", color=INK)
ax.text(21, len(phases)-0.25, "PSM 2", ha="center", fontsize=11, fontweight="bold", color=INK)

# milestones as triangles (below axis)
def mstones(ms,offset):
    for i,(wk,label) in enumerate(ms):
        x=wk+offset-0.5
        ax.plot(x,-0.75,marker="^",markersize=11,color=AMBER,clip_on=False)
        ylab=-1.35 if i%2==0 else -1.8   # stagger to avoid overlap
        ax.text(x,ylab,label,ha="center",va="top",fontsize=7,color=AMBER)
mstones(milestones_p1,0); mstones(milestones_p2,14)

ax.set_yticks(list(Y.values())); ax.set_yticklabels(phases,fontsize=9)
ax.set_ylim(-2.2,len(phases)+0.2)
ax.set_xlim(0,28)
ax.set_xticks(list(range(1,29)))
ax.set_xticklabels([str(w) for w in list(range(1,15))+list(range(1,15))],fontsize=7)
ax.set_xlabel("Week",fontsize=9)
ax.set_title("RapidTruth Project Schedule (Agile) \u2014 PSM 1 and PSM 2",fontsize=12,color=INK,pad=12)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.legend(handles=[Patch(fc=TEAL,ec=INK,label="PSM 1 phase"),
                   Patch(fc=TEAL2,ec=INK,label="PSM 2 phase"),
                   plt.Line2D([0],[0],marker="^",color="w",markerfacecolor=AMBER,markersize=10,label="Milestone")],
          loc="upper right",fontsize=7,frameon=False,ncol=3,bbox_to_anchor=(1,1.14))
fig.tight_layout()
fig.savefig(OUT,dpi=150,bbox_inches="tight"); print("saved",OUT)
