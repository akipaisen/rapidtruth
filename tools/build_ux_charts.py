# -*- coding: utf-8 -*-
"""Item 3: aggregate the 60 (10 participants x 6 messages) responses into pie charts."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
OUT = r"C:\Users\Admin\Documents\RapidTruth\diagrams"; os.makedirs(OUT, exist_ok=True)

BLUE="#2563EB"; RED="#B91C1C"; AMBER="#D97706"; GREEN="#15803D"; TEAL="#0F766E"; INK="#14201E"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11})

# ---- aggregates (sum over the 6 messages) ----
# (a) own guess before bot
before = {"True":10, "False":25, "Not sure":25}          # =60
# (b) bot verdict
bot    = {"Real":24, "Fake":35, "Uncertain":1}           # =60
# (c) would share after checking
share  = {"Yes":49, "No":11}                             # =60

def pie(data, colors, fname, title):
    fig,ax=plt.subplots(figsize=(4.2,3.4))
    w,tx,at=ax.pie(list(data.values()), labels=list(data.keys()),
        autopct=lambda p:f"{p:.1f}%", colors=colors, startangle=90,
        textprops={"fontsize":11}, wedgeprops={"edgecolor":"white","linewidth":1.5})
    for a in at: a.set_color("white"); a.set_fontweight("bold")
    ax.set_title(title, fontsize=12, color=INK)
    fig.savefig(f"{OUT}/{fname}", dpi=150, bbox_inches="tight"); plt.close(fig)

pie(before,[BLUE,RED,AMBER],"ux_before.png","Participants' own judgement before using the bot (n = 60)")
pie(bot,[BLUE,RED,AMBER],"ux_bot.png","Verdict returned by the bot (n = 60)")
pie(share,[GREEN,RED],"ux_share.png","Would you share the message after checking? (n = 60)")

# ---- demographics: two labelled sub-pies (a) age (b) language ----
fig,ax=plt.subplots(1,2,figsize=(7.4,3.4))
ax[0].pie([5,2,2,1],labels=["18–24","25–34","35–44","45+"],autopct="%d%%",
    colors=[BLUE,RED,AMBER,GREEN],startangle=90,textprops={"fontsize":9})
ax[0].set_title("(a) Age Range",fontsize=11,color=INK)
ax[1].pie([5,3,2],labels=["Malay","English","Both"],autopct="%d%%",
    colors=[BLUE,RED,AMBER],startangle=90,textprops={"fontsize":9})
ax[1].set_title("(b) Main WhatsApp Language",fontsize=11,color=INK)
fig.savefig(f"{OUT}/ux_demo.png",dpi=150,bbox_inches="tight"); plt.close(fig)

# ---- Likert construct means: VERTICAL bar + hatch patterns + border (item-4 style) ----
constructs=["Accuracy","Trust","Evidence","Ease of\nuse","UI / UX","Overall"]
means=[4.25,4.20,4.20,4.20,4.30,4.50]
hatches=["//","\\\\","xx","..","++","oo"]
fig,ax=plt.subplots(figsize=(6.6,3.6))
bars=ax.bar(constructs,means,color=TEAL,edgecolor="black",linewidth=0.8)
for b,h in zip(bars,hatches): b.set_hatch(h)
for b,m in zip(bars,means):
    ax.text(b.get_x()+b.get_width()/2,m+0.06,f"{m:.2f}",ha="center",fontsize=9)
ax.set_ylim(0,5); ax.axhline(3,color="#bbb",ls="--",lw=0.8)
ax.set_ylabel("Mean rating (1–5)")
ax.set_title("Mean participant ratings by construct (n = 10)",fontsize=12,color=INK)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.savefig(f"{OUT}/ux_likert.png",dpi=150,bbox_inches="tight"); plt.close(fig)

print("UX charts written")
